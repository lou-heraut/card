#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Le nom d'une variable passe dans `meta.global`, sans changer de nom.

    python scripts/nomenclature/migrate_format.py          # vérifie
    python scripts/nomenclature/migrate_format.py --write  # réécrit

Étape B2 de `dev/plans/2026-12-08_nomenclature-application.md`, point 13
du plan de nomenclature. Pour chaque fiche : la ligne `variable` de
`meta.en` passe telle quelle en tête de `meta.global`, celle de `meta.fr`
disparaît (le nom français ne recopie pas le nom, décidé le 2026-12-08),
et le bloc `global` remonte en tête de `meta`, la signature se lisant
d'abord. Le texte est déplacé, jamais réécrit par YAML : les commentaires
et la mise en forme restent. Chaque fiche réécrite est relue, et son
contenu doit être le même au déplacement près.
"""

import sys
from pathlib import Path

import yaml

CARDS = Path(__file__).resolve().parents[2] / "src" / "card" / "cards"


def _indent(line):
    return len(line) - len(line.lstrip(" "))


def _block(lines, start):
    """Fin (exclue) du bloc qui commence à `start` : la première ligne non
    vide moins indentée que son contenu."""
    head = _indent(lines[start])
    end = start + 1
    while end < len(lines) and (not lines[end].strip()
                                or _indent(lines[end]) > head):
        end += 1
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    return end


def _find(lines, text, start=0, stop=None):
    for i in range(start, stop if stop is not None else len(lines)):
        if lines[i].rstrip("\n") == text:
            return i
    raise ValueError(f"{text!r} introuvable")


def migrate(text):
    """Le texte d'une fiche au nouveau format."""
    lines = text.splitlines(keepends=True)
    meta = _find(lines, "meta:")
    meta_end = _block(lines, meta)
    blocks = {}
    for name in ("en", "fr", "global"):
        i = _find(lines, f"  {name}:", meta, meta_end)
        blocks[name] = (i, _block(lines, i))

    def body(name):
        i, j = blocks[name]
        return lines[i + 1:j]

    def without_variable(content):
        for k, line in enumerate(content):
            if line.startswith("    variable:"):
                j = k + 1
                while j < len(content) and content[j].strip() and (
                        _indent(content[j]) > 4
                        or content[j].lstrip().startswith("- ")):
                    j += 1
                return content[:k] + content[j:], content[k:j]
        raise ValueError("variable absent")

    en, variable = without_variable(body("en"))
    fr, _ = without_variable(body("fr"))
    new_meta = (["meta:\n", "  global:\n"] + variable + body("global")
                + ["\n", "  en:\n"] + en + ["\n", "  fr:\n"] + fr)
    return "".join(lines[:meta] + new_meta + lines[meta_end:])


def check(old, new):
    """Le même contenu, au déplacement du nom près."""
    a, b = yaml.safe_load(old), yaml.safe_load(new)
    variable = a["meta"]["en"].pop("variable")
    a["meta"]["fr"].pop("variable")
    assert b["meta"]["global"].pop("variable") == variable
    assert a == b
    assert list(b["meta"]) == ["global", "en", "fr"]
    assert "variable" not in b["meta"]["en"] and "variable" not in b["meta"]["fr"]


def main():
    write = "--write" in sys.argv
    paths = sorted(CARDS.rglob("*.yaml"))
    for p in paths:
        old = p.read_text(encoding="utf-8")
        new = migrate(old)
        check(old, new)
        if write:
            p.write_text(new, encoding="utf-8")
    print(f"{len(paths)} fiches {'réécrites' if write else 'vérifiées'}")


if __name__ == "__main__":
    main()
