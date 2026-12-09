"""Validation croisée corpus complet : exécute chaque fiche YAML via CARD_py
et compare aux sorties R (tests/data/R_corpus/).

Produit tests/data/corpus_report.csv avec une ligne par (fiche, variable) :
    status ∈ ok | ok_approx | diff | divergence | RÉGRESSION | py_error
             | r_error | r_missing | empty | no_common_cols
et imprime une synthèse par statut, puis ce qui reste à examiner.

Comparaison générique :
- jointure sur id (+ date exacte si présente des deux côtés) ;
- colonnes numériques communes comparées à tolérance relative 1e-6 ;
- ok_approx : ≥ 95 %% des valeurs identiques (divergences de bord attendues,
  ex. convention rolling pandas vs RcppRoll pour k pair) ;
- `r_only`, `py_only` : les lignes où un seul côté a une valeur. Elles
  comptent dans la part des valeurs identiques, et la synthèse les liste à
  part, hors des fiches du manifeste : sans elles, une année que le R
  garde et que Python écarte passe pour une égalité (l'été 1990 de S002,
  dev/r-origin.md).

Les fiches du manifeste (tests/data/known_divergences.yaml) sont jugées
contre leur résultat Python figé en mode normal. En mode
`CARD_ROLL_COMPAT=rcpp`, ce résultat ne vaut plus, puisqu'il a été figé
dans l'autre mode : elles sont jugées contre le R, et un écart y est une
`divergence` connue, pas une régression.
"""

import hashlib
import json
import os
import sys
import traceback
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).parent))
import conftest  # noqa: F401  (chemins card/stase sans installation)
import make_test_data  # noqa: E402
warnings.filterwarnings("ignore")

from card import CARD_extraction  # noqa: E402
from card.extraction import _DEFAULT_CARD_DIR  # noqa: E402

TESTS = Path(__file__).parent
R_ROOT = TESTS / "data" / "R_corpus"
CARD_YML = _DEFAULT_CARD_DIR

RTOL = 1e-6
ATOL = 1e-9
RCPP = os.environ.get("CARD_ROLL_COMPAT") == "rcpp"

# Fiches par horizon (delta-*_H, n-*_H) : les dates d'horizon sont désormais
# des colonnes d'ENTRÉE (comme Q_lim pour rp-*), fournies par l'appelant, et
# les horizons viennent du suffixe. On rejoue les mêmes valeurs qu'avant
# (anciens meta.global.horizons, identiques dans tout le corpus) pour comparer
# aux goldens R calculés sur ces horizons.
HORIZON_COLS = {
    "ref_start": "1976-01-01", "ref_end": "2005-08-31",
    "horizon_start_H1": "2021-01-01", "horizon_end_H1": "2050-12-31",
    "horizon_start_H2": "2041-01-01", "horizon_end_H2": "2070-12-31",
    "horizon_start_H3": "2070-01-01", "horizon_end_H3": "2099-12-31",
}
HORIZON_SUFFIX = ["H1", "H2", "H3"]

# Fiches dont la sortie Python diverge VOLONTAIREMENT/CONNUEMENT de R
# (raison dans le manifeste tests/data/known_divergences.yaml). Elles sont
# validées contre un golden PYTHON (tests/data/py_golden/, non-régression),
# pas contre le golden R (parité impossible par décision). Voir dev/r-origin.md.
PY_GOLDEN = TESTS / "data" / "py_golden"
_div_path = TESTS / "data" / "known_divergences.yaml"
KNOWN_DIVERGENCES = (yaml.safe_load(_div_path.read_text(encoding="utf-8"))
                     if _div_path.exists() else {})


# Fiches que le paquet R ne calculait qu'à l'intérieur d'une fiche qui
# regroupait des variables : les étiages saisonniers, et celles créées le
# 2026-12-08 au retrait des regroupements. Leurs sorties R se lisent dans
# le dossier de ce regroupement, dont elles prennent les colonnes de même
# nom.
R_SOURCE = {
    **{f"{m}LF_{s}": f"allLF_{s}"
       for m in ("start", "center", "end", "dt", "v")
       for s in ("summer", "winter")},
    **{f"delta-{m}LF_{s}_H": f"delta-allLF_{s}_H"
       for m in ("start", "center", "end", "dt", "v")
       for s in ("summer", "winter")},
    "Rl_ratio": "RA_ratio", "Rs_ratio": "RA_ratio",
}

# La référence R est rangée sous les noms d'avant la nomenclature. Pour
# chaque fiche renommée le 2026-12-09, son ancien nom et ceux de ses
# colonnes de sortie, dans la table que le renommage a écrite
# (scripts/nomenclature/apply_renaming.py). R_SOURCE et R_COLUMNS
# parlent de ces anciens noms.
FORMER = json.loads((TESTS / "data" / "former_names.json").read_text(
    encoding="utf-8"))

# Colonnes que Python avait déjà renommées avant la nomenclature, et que
# la référence R garde sous leur nom d'origine (dev/renaming.md).
R_COLUMNS = {f"mean-RSA_{s}": f"mean-RA_{s}"
             for s in ("DJF", "MAM", "JJA", "SON")}


def to_float(s):
    return pd.Series(s).astype("Float64").to_numpy(dtype=float, na_value=np.nan)


def find_yaml_cards():
    cards = {}
    for p in sorted(CARD_YML.rglob("*.yaml")):
        cards[p.stem] = p
    return cards


def compare_frames(r_df, p_df, id_col="id"):
    """Compare toutes les colonnes numériques communes. Retourne une liste
    de dicts (variable, n_common, n_equal, max_diff, status)."""
    p_df = p_df.copy()
    r_df = r_df.copy()

    # harmonise les noms de colonne date
    r_date = next((c for c in r_df.columns if c.lower() == "date"), None)
    p_date = next((c for c in p_df.columns if c.lower() == "date"), None)
    keys = [id_col]
    if r_date and p_date:
        r_df["_date"] = pd.to_datetime(r_df[r_date])
        p_df["_date"] = pd.to_datetime(p_df[p_date])
        keys.append("_date")

    num_r = {c for c in r_df.columns
             if c not in (id_col, r_date, "_date")
             and pd.api.types.is_numeric_dtype(pd.Series(to_float(r_df[c])))}
    num_p = set(p_df.columns) - {id_col, p_date, "_date"}
    common = sorted(num_r & num_p)
    if not common:
        return [{"variable": "", "n_common": 0, "n_equal": 0, "r_only": 0,
                 "py_only": 0, "max_diff": np.nan,
                 "status": "no_common_cols"}]

    # doublons de clés (ex. sorties ragged sans date) → alignement par rang
    if (r_df.duplicated(keys).any() or p_df.duplicated(keys).any()):
        r_df["_rank"] = r_df.groupby(keys, observed=True).cumcount()
        p_df["_rank"] = p_df.groupby(keys, observed=True).cumcount()
        keys = keys + ["_rank"]

    m = r_df[keys + common].merge(p_df[keys + list(common)], on=keys,
                                  how="outer", suffixes=("_R", "_P"))
    out = []
    for c in common:
        rv = to_float(m[f"{c}_R"])
        pv = to_float(m[f"{c}_P"])
        both = ~np.isnan(rv) & ~np.isnan(pv)
        r_only = int((~np.isnan(rv) & np.isnan(pv)).sum())
        py_only = int((np.isnan(rv) & ~np.isnan(pv)).sum())
        na_mismatch = r_only + py_only
        n_common = int(both.sum())
        if n_common == 0 and na_mismatch == 0:
            out.append({"variable": c, "n_common": 0, "n_equal": 0,
                        "r_only": 0, "py_only": 0, "max_diff": np.nan,
                        "status": "empty"})
            continue
        eq = np.isclose(rv[both], pv[both], rtol=RTOL, atol=ATOL)
        n_eq = int(eq.sum())
        max_diff = float(np.max(np.abs(rv[both] - pv[both]))) if n_common else np.nan
        frac = (n_eq / (n_common + na_mismatch)) if (n_common + na_mismatch) else 0
        if frac == 1.0:
            status = "ok"
        elif frac >= 0.95:
            status = "ok_approx"
        else:
            status = "diff"
        out.append({"variable": c, "n_common": n_common, "n_equal": n_eq,
                    "r_only": r_only, "py_only": py_only,
                    "max_diff": max_diff, "status": status})
    return out


def _verifier_l_entree():
    """La référence R est gelée : elle ne vaut que face à SON entrée.

    `R_corpus/` a été produit par le paquet R sur un `test_data.csv`
    précis. Ce fichier est hors git, entièrement refabriqué par
    `make_test_data.py` depuis la graine 42 ; son empreinte, elle, est
    gelée à côté de la référence. Si un jour le générateur change, la
    comparaison n'a plus de sens, et elle doit s'arrêter au lieu de
    rendre des divergences qu'on croirait dues au code.
    """
    empreinte = R_ROOT / "_input.md5"
    if not empreinte.exists():
        return
    csv = TESTS / "data" / "test_data.csv"
    attendu = empreinte.read_text(encoding="utf-8").strip()
    obtenu = hashlib.md5(csv.read_bytes()).hexdigest()
    if obtenu != attendu:
        sys.exit(
            f"L'entrée ne correspond pas à la référence R gelée.\n"
            f"  {csv.name} : {obtenu}\n"
            f"  attendu    : {attendu}\n"
            "La référence de tests/data/R_corpus/ a été produite sur une "
            "autre entrée : soit make_test_data.py a changé, soit le "
            "fichier a été édité. Comparer les deux ne dirait plus rien "
            "sur le portage.")


def main(only=None):
    _verifier_l_entree()
    data = make_test_data.read()
    r_status = pd.read_csv(R_ROOT / "_status.csv").set_index("card")
    yaml_cards = find_yaml_cards()

    rows = []
    names = sorted(yaml_cards) if only is None else only
    for name in names:
        former = FORMER.get(name, {"card": name, "columns": {}})
        r_name = R_SOURCE.get(former["card"], former["card"])
        r_ok = (r_name in r_status.index
                and r_status.loc[r_name, "status"] == "ok")
        r_dir = R_ROOT / r_name

        try:
            if name.endswith("_H"):
                d = data.copy()
                for _c, _v in HORIZON_COLS.items():
                    d[_c] = pd.Timestamp(_v)
                res = CARD_extraction(d, CARD_name=[name],
                                      path=yaml_cards[name].parent,
                                      suffix=HORIZON_SUFFIX)
            else:
                res = CARD_extraction(data, CARD_name=[name],
                                      path=yaml_cards[name].parent)
            p_df = res["data"][name]
            py_status = "ok"
        except Exception as e:
            p_df = None
            py_status = f"py_error: {type(e).__name__}: {e}"

        # Divergence connue de R : on juge contre le golden PYTHON
        # (non-régression), pas contre R. 'divergence' = attendu (matche le
        # golden Python) ; 'RÉGRESSION' = la sortie Python a changé. Le
        # golden est figé en mode normal : en mode rcpp, on juge contre R.
        known = name in KNOWN_DIVERGENCES
        if known and not RCPP:
            if p_df is None:
                rows.append({"card": name, "variable": "", "status": "py_error",
                             "detail": py_status[:200]})
                traceback.print_exc()
                continue
            pygold = pd.read_csv(PY_GOLDEN / f"{name}.csv")
            for cmp_row in compare_frames(pygold, p_df):
                cmp_row["status"] = ("divergence" if cmp_row["status"] == "ok"
                                     else "RÉGRESSION")
                rows.append({"card": name, **cmp_row,
                             "detail": KNOWN_DIVERGENCES[name][:70]})
            print(f"[div]  {name}")
            continue

        if not r_ok:
            msg = (r_status.loc[r_name, "message"] if r_name in r_status.index
                   else "absent")
            rows.append({"card": name, "variable": "", "status": "r_error",
                         "detail": str(msg)[:120]})
            continue
        if p_df is None:
            rows.append({"card": name, "variable": "", "status": "py_error",
                         "detail": py_status[:200]})
            traceback.print_exc()
            continue

        r_files = sorted(r_dir.glob("*.csv"))
        if not r_files:
            rows.append({"card": name, "variable": "", "status": "r_missing",
                         "detail": ""})
            continue
        r_df = pd.concat([pd.read_csv(f) for f in r_files], axis=0) \
            if len(r_files) > 1 and all(
                set(pd.read_csv(f, nrows=0).columns)
                == set(pd.read_csv(r_files[0], nrows=0).columns)
                for f in r_files) else pd.read_csv(r_files[0])
        if len(r_files) > 1 and len(r_df) == len(pd.read_csv(r_files[0])):
            # fichiers hétérogènes : fusion sur colonnes communes id/date
            r_df = pd.read_csv(r_files[0])
            for f in r_files[1:]:
                other = pd.read_csv(f)
                on = [c for c in ("id", "date") if
                      c in r_df.columns and c in other.columns]
                r_df = r_df.merge(other, on=on, how="outer")
        r_df = r_df.rename(columns={R_COLUMNS.get(old, old): new for new, old
                                    in former["columns"].items()})

        for cmp_row in compare_frames(r_df, p_df):
            detail = ""
            if known and cmp_row["status"] != "ok":
                cmp_row["status"] = "divergence"
                detail = KNOWN_DIVERGENCES[name][:70]
            rows.append({"card": name, **cmp_row, "detail": detail})
        print(f"[done] {name}")

    report = pd.DataFrame(rows)
    report.to_csv(TESTS / "data" / "corpus_report.csv", index=False)

    print("\n=== Synthèse ===")
    print(report["status"].value_counts().to_string())
    print("  ('divergence' = écart connu et documenté avec R, validé contre "
          "le golden Python ; voir known_divergences.yaml)")
    # 'diff' = écart R sur une fiche censée matcher R ; 'RÉGRESSION' = une
    # fiche à divergence connue a changé de sortie Python. Les deux à investiguer.
    bad = report[report["status"].isin(
        ["diff", "RÉGRESSION", "py_error", "no_common_cols"])]
    if len(bad):
        print("\n=== À investiguer ===")
        print(bad.to_string(index=False, max_colwidth=80))
    # Une ligne où un seul côté a une valeur n'est pas une valeur fausse,
    # mais elle n'est pas une égalité non plus : elle se montre, hors des
    # fiches du manifeste, dont l'écart a déjà sa raison écrite.
    one_side = report[((report["r_only"].fillna(0)
                        + report["py_only"].fillna(0)) > 0)
                      & (report["status"] != "divergence")]
    if len(one_side):
        print("\n=== Valeurs d'un seul côté (r_only : le R seul, "
              "py_only : Python seul) ===")
        print(one_side[["card", "variable", "n_common", "n_equal", "r_only",
                        "py_only", "status"]].to_string(index=False))


if __name__ == "__main__":
    only = sys.argv[1:] or None
    main(only)
