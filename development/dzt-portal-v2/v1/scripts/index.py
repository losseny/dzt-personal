#!/usr/bin/env python3
"""De index van alle functionaliteiten van v1, uit de geschreven modules.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/v1/scripts/index.py

Leest alleen in modules/. Schrijft index/index.md (een regel per module) en per domein index/<domein>.md (een regel per
functionaliteit: code, naam, stand in v1 en het bestand). De naam komt uit de kop van het bestand (`# CODE-NN naam`), de stand uit de
regel `- **Stand in v1:**`, ingekort tot het eerste zinsdeel.
"""
import os
import re
from collections import defaultdict

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(BASIS, "modules")
KOP = re.compile(r"^# ([A-Z]{3})-(\d+)[a-z]? (.+)$", re.M)
STAND = re.compile(r"^- \*\*Stand in v1:\*\* (.+)$", re.M)


def kort(s):
    s = re.split(r"[;.(]| \[", s, 1)[0].strip()
    return s[:60] + ("…" if len(s) > 60 else "")


rijen = defaultdict(lambda: defaultdict(list))
zonder = []
verplaatst = []
for r, ds, fs in os.walk(MOD):
    if "/functionaliteiten" not in r.replace(os.sep, "/"):
        continue
    for f in sorted(fs):
        if not f.endswith(".md"):
            continue
        p = os.path.join(r, f)
        t = open(p, encoding="utf-8").read()
        k = KOP.search(t)
        rel = os.path.relpath(p, MOD).replace(os.sep, "/")
        dom, mod = rel.split("/")[:2]
        if not k:
            zonder.append(rel)
            continue
        if "**Verplaatst" in t and "- **Wat:**" not in t:
            # Alleen nog een verwijzing na een verplaatsing (besluit Losseny, 21 december 2026): telt niet mee.
            verplaatst.append((k.group(1), int(k.group(2)), k.group(3).strip(), rel))
            continue
        s = STAND.search(t)
        rijen[dom][mod].append((k.group(1), int(k.group(2)), k.group(3).strip(), kort(s.group(1)) if s else "[onbekend]", rel))


def titel(dom):
    p = os.path.join(MOD, dom, dom + ".md")
    return open(p, encoding="utf-8").readline().lstrip("# ").strip() if os.path.exists(p) else dom


def schrijf(naam, tekst):
    p = os.path.join(BASIS, "index", naam)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as h:
        h.write(tekst.rstrip() + "\n")


MEET = "**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/index.py` uit de bestanden in `modules/`.\n\n"
totaal = 0
uit = "# Alle functionaliteiten van v1\n\n" + MEET + "Per domein een lijst met elke functionaliteit. De beschrijving staat in het bestand van de functionaliteit.\n\n"
uit += "| Domein | Module | Functionaliteiten | Lijst |\n|---|---|---|---|\n"
for dom in sorted(rijen):
    d = f"# Functionaliteiten: {titel(dom)}\n\n" + MEET + "Overzicht van alle domeinen: [index.md](index.md).\n"
    for mod in sorted(rijen[dom]):
        lijst = sorted(rijen[dom][mod], key=lambda x: (x[0], x[1]))
        totaal += len(lijst)
        uit += f"| {titel(dom)} | [{mod}](../modules/{dom}/{mod}/{mod}.md) | {len(lijst)} | [{dom}.md]({dom}.md) |\n"
        d += f"\n## {mod}\n\nModule: [{mod}](../modules/{dom}/{mod}/{mod}.md).\n\n| Code | Functionaliteit | Stand in v1 |\n|---|---|---|\n"
        for code, nr, naam, stand, rel in lijst:
            d += f"| [{code}-{nr:02d}](../modules/{rel}) | {naam} | {stand} |\n"
    schrijf(f"{dom}.md", d)
uit += f"\nTotaal: **{totaal}** functionaliteiten in {sum(len(v) for v in rijen.values())} modules.\n"
if verplaatst:
    uit += "\n## Verplaatst\n\nDeze functionaliteiten zijn na een verplaatsing in de indeling alleen nog een verwijzing naar de nieuwe plek; ze tellen niet mee.\n\n| Code | Functionaliteit | Bestand |\n|---|---|---|\n"
    uit += "".join(f"| {c}-{n:02d} | {naam} | [{rel}](../modules/{rel}) |\n" for c, n, naam, rel in sorted(verplaatst))
if zonder:
    uit += "\n## Bestanden in `functionaliteiten/` zonder kop in de vorm `# CODE-NN naam`\n\n" + "".join(f"- `{z}`\n" for z in zonder)
schrijf("index.md", uit)
print(totaal, "functionaliteiten;", len(zonder), "bestanden zonder kop")
