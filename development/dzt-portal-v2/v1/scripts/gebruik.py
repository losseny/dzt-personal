#!/usr/bin/env python3
"""Wie gebruikt een bestand van de portaalrepo, per module van de indeling.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/v1/scripts/gebruik.py <pad naar dzt-portal op het meetpunt> <bestand> [<bestand> ...]
    python3 -I development/dzt-portal-v2/v1/scripts/gebruik.py <pad> --scripts

Leest alleen. Per bestand: de module waar het nu staat, welke bestanden het gebruiken (met hun module) en welke bestanden het zelf
gebruikt (met hun module). Met --scripts gebeurt dat voor elk bestand in scripts/.

Hoe "gebruiken" is bepaald: voor een `.mjs`- of `.js`-bestand de `import ... from '...'` en `import('...')` met een relatief pad,
opgelost naar een bestand in de repo. Voor elk ander bestand (en als aanvulling) de bestandsnaam als tekst in een ander bestand.
Toetsbestanden tellen apart. Wat via een opgebouwd pad of een naam in een lijst wordt geladen, ziet dit script niet.
"""
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

REPO = os.path.abspath(os.path.expanduser(sys.argv[1]))
HIER = os.path.dirname(os.path.abspath(__file__))
bestanden = [f for f in subprocess.run(["git", "-C", REPO, "ls-files"], check=True, capture_output=True, text=True).stdout.split("\n") if f]
bset = set(bestanden)

modules = json.loads(subprocess.run([sys.executable, "-I", os.path.join(HIER, "indeling.py"), REPO, "--json"], capture_output=True, text=True).stdout)
van = {}
for x in modules:
    for f in bestanden:
        if any(f.startswith(d + "/") for d in x["mappen"]) and f not in van:
            van[f] = x["naam"]
    for f in x["bestanden"]:
        van[f] = x["naam"]
    for d, lijst in x["delen"].items():
        for f in (x.get("delen_rest", []) if lijst == "rest" else [f"{d}/{b}" for b in lijst]):
            van[f] = x["naam"]
# een verdeelde map gaat voor op een hele map
for x in modules:
    for d, lijst in x["delen"].items():
        for f in (x.get("delen_rest", []) if lijst == "rest" else [f"{d}/{b}" for b in lijst]):
            van[f] = x["naam"]


def lees(f):
    try:
        with open(os.path.join(REPO, f), encoding="utf-8") as h:
            return h.read()
    except (OSError, UnicodeDecodeError):
        return ""


IMP = re.compile(r"""(?:from\s+|import\s*\(\s*|import\s+)['"](\.{1,2}/[^'"]+)['"]""")
uit = defaultdict(set)  # bestand -> wat het importeert
door = defaultdict(set)  # bestand -> wie het importeert
for f in bestanden:
    if not f.endswith((".mjs", ".js")) or f.startswith("docs/"):
        continue
    for m in IMP.finditer(lees(f)):
        doel = os.path.normpath(os.path.join(os.path.dirname(f), m.group(1))).replace(os.sep, "/")
        if doel in bset:
            uit[f].add(doel)
            door[doel].add(f)

is_toets = lambda f: "toets" in os.path.basename(f)
tekst = [f for f in bestanden if f.endswith((".mjs", ".js", ".html", ".py", ".json")) and not f.startswith(("docs/", "migraties/"))]


def per_module(fs):
    d = defaultdict(list)
    for f in sorted(fs):
        d[van.get(f, "[niet ingedeeld]")].append(f)
    return "; ".join(f"**{m}** ({len(v)}): " + ", ".join(f"`{x}`" for x in v) for m, v in sorted(d.items(), key=lambda kv: -len(kv[1]))) or "geen"


doel = [f for f in bestanden if f.startswith("scripts/")] if sys.argv[2:] == ["--scripts"] else sys.argv[2:]
for f in doel:
    if f not in bset:
        print(f"## `{f}`\n\nBestaat niet op het meetpunt.\n")
        continue
    gebruikers = set(door[f])
    naam = os.path.basename(f)
    if not f.endswith(".mjs"):
        gebruikers |= {g for g in tekst if g != f and naam in lees(g)}
    echt = {g for g in gebruikers if not is_toets(g)}
    print(f"## `{f}`\n")
    print(f"- Staat nu bij: **{van.get(f, '[niet ingedeeld]')}** ({lees(f).count(chr(10))} regels)")
    print(f"- Gebruikt door: {per_module(echt)}")
    print(f"- Gebruikt door toetsen: {per_module(gebruikers - echt)}")
    print(f"- Gebruikt zelf: {per_module(uit[f])}\n")
