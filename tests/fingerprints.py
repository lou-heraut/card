"""Les empreintes des sorties de toutes les fiches du corpus.

    python tests/fingerprints.py           # compare à l'état figé
    python tests/fingerprints.py --write   # fige l'état actuel

Pourquoi. Les résultats de référence complets ne tiennent que les fiches
qui divergent du paquet R (`tests/data/py_golden/`), et le corpus entier
n'est comparé au R que par `tests/run_py_corpus.py`, hors de la suite.
Mesuré le 2026-12-08 : 18 fiches sur 226 étaient gardées par la suite.
Un fichier de référence complet par fiche pèserait des mégaoctets ; une
empreinte par colonne tient en quelques lignes et voit tout changement de
valeur, sauf une permutation qui garderait les mêmes statistiques.

L'empreinte d'une colonne : nombre de valeurs et de lacunes, somme,
moyenne, écart-type, extrêmes et quartiles, sur la station S001 des
données de test (1970-2100). Une colonne de dates se compte en jours,
une colonne de texte par un condensé. L'ordre des colonnes en fait
partie : c'est aussi la garde des noms.

Figer de nouveau, c'est décider qu'un changement de valeur est voulu :
il se trace comme tout changement de sortie (version majeure de la
fiche, `CHANGELOG.md`, et `dev/r-origin.md` si la parité R se rompt).
Au renommage, les clés se renomment par la table, et les valeurs doivent
rester égales (`dev/plans/2026-12-08_nomenclature-application.md`).
"""

import hashlib
import json
import math
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STORE = HERE / "data" / "corpus_fingerprints.json"
STATION = "S001"
# Les horizons de run_py_corpus.py, et un seuil fourni pour les fiches
# rp-, qu'aucune autre référence ne calcule.
HORIZON_COLS = {
    "ref_start": "1976-01-01", "ref_end": "2005-08-31",
    "horizon_start_H1": "2021-01-01", "horizon_end_H1": "2050-12-31",
    "horizon_start_H2": "2041-01-01", "horizon_end_H2": "2070-12-31",
    "horizon_start_H3": "2070-01-01", "horizon_end_H3": "2099-12-31",
}
HORIZON_SUFFIX = ["H1", "H2", "H3"]
Q_LIM = 3.5      # dans la plage des QMNA et VCN de la station (3,2 à 5,1)
KEYS = ("id", "date", "yearday")
# La tolérance des résultats de référence (test_py_golden.py), éprouvée
# par le CI, qui installe stase depuis GitHub et les dernières versions de
# numpy et pandas, sur deux versions de Python.
RTOL, ATOL = 1e-9, 1e-12


def data():
    """La station des données de test, avec ses colonnes de paramètre."""
    import conftest  # noqa: F401  (chemins, et fabrique les données)
    d = pd.read_csv(HERE / "data" / "test_data.csv", parse_dates=["date"])
    d = d[d["id"] == STATION].copy()
    d["Q_lim"] = Q_LIM
    return d


def card_ids():
    from card.extraction import _DEFAULT_CARD_DIR
    return sorted(p.stem for p in Path(_DEFAULT_CARD_DIR).rglob("*.yaml"))


def run(card_id, d):
    """La sortie d'une fiche sur la station."""
    from card import extract
    warnings.filterwarnings("ignore")
    if card_id.endswith("_H"):
        d = d.copy()
        for col, value in HORIZON_COLS.items():
            d[col] = pd.Timestamp(value)
        return extract(d, cards=[card_id],
                       suffix=HORIZON_SUFFIX)["data"][card_id]
    return extract(d, cards=[card_id])["data"][card_id]


def _column(s):
    if pd.api.types.is_datetime64_any_dtype(s):
        values = (s - pd.Timestamp("1970-01-01")).dt.days.astype("float64")
    elif pd.api.types.is_bool_dtype(s) or pd.api.types.is_numeric_dtype(s):
        values = pd.to_numeric(s, errors="coerce").astype("float64")
    else:
        text = "|".join("" if pd.isna(v) else str(v) for v in s)
        return {"n": int(len(s)),
                "text": hashlib.sha1(text.encode()).hexdigest()[:16]}
    v = values.to_numpy()
    ok = v[~np.isnan(v)]
    fp = {"n": int(ok.size), "nan": int(v.size - ok.size)}
    if ok.size:
        q25, q50, q75 = np.quantile(ok, [0.25, 0.5, 0.75])
        fp.update(sum=float(ok.sum()), mean=float(ok.mean()),
                  std=float(ok.std()), min=float(ok.min()),
                  max=float(ok.max()), q25=float(q25), q50=float(q50),
                  q75=float(q75))
    return fp


def fingerprint(out):
    """L'empreinte d'une sortie : ses colonnes, dans l'ordre, et chacune."""
    fp = {"columns": list(out.columns), "rows": int(len(out)), "values": {}}
    if "date" in out:
        dates = pd.to_datetime(out["date"])
        fp["dates"] = [str(dates.min().date()), str(dates.max().date())]
    for col in out.columns:
        if col not in KEYS:
            fp["values"][col] = _column(out[col])
    return fp


def differences(expected, got):
    """Ce qui diffère entre deux empreintes, en phrases."""
    out = []
    for key in ("columns", "rows", "dates"):
        if expected.get(key) != got.get(key):
            out.append(f"{key} : {expected.get(key)} devenu {got.get(key)}")
    for col, e in expected["values"].items():
        g = got["values"].get(col)
        if g is None:
            continue
        for stat in sorted(set(e) | set(g)):
            ev, gv = e.get(stat), g.get(stat)
            if stat in ("n", "nan", "text") or ev is None or gv is None:
                same = ev == gv
            else:
                same = math.isclose(ev, gv, rel_tol=RTOL, abs_tol=ATOL)
            if not same:
                out.append(f"{col}.{stat} : {ev} devenu {gv}")
    return out


def load():
    return json.loads(STORE.read_text(encoding="utf-8"))


def main():
    sys.path.insert(0, str(HERE))
    d = data()
    current = {cid: fingerprint(run(cid, d)) for cid in card_ids()}
    if "--write" in sys.argv:
        STORE.write_text(json.dumps(current, indent=1, sort_keys=True,
                                    ensure_ascii=False) + "\n",
                         encoding="utf-8")
        print(f"{len(current)} fiches figées dans {STORE}")
        return
    stored = load()
    for cid in sorted(set(stored) | set(current)):
        if cid not in stored or cid not in current:
            print(f"{cid} : {'nouvelle' if cid in current else 'disparue'}")
            continue
        for diff in differences(stored[cid], current[cid]):
            print(f"{cid} : {diff}")


if __name__ == "__main__":
    main()
