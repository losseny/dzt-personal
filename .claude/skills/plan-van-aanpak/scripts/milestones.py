#!/usr/bin/env python3
"""De milestones van een roadmap: de indeling, de overzichten en de controle. SJABLOON uit de skill plan-van-aanpak.

AANPASSEN PER PROJECT: de lijst MILESTONES en NIET_MEE hieronder, en project.json naast dit script. De ontleding staat in de map
`v1` naast de map van de roadmap (zo levert de skill code-ontleden hem op).

Gebruik (vanuit de map waar de documentatie staat):

    python3 -I <map van het project>/roadmap/scripts/milestones.py            # overzichten en controle
    python3 -I <map van het project>/roadmap/scripts/milestones.py --json     # de werklijst per domein, voor de schrijvers

De indeling staat hieronder in MILESTONES: welke module van v1 in welke milestone valt, de volgorde en de zin die zegt wanneer een
milestone af is. Een wijziging in de indeling is een wijziging in dit bestand.

Het script leest de features uit milestones/<milestone>/<module>/*.md. Een feature noemt onder "## Vervangt uit v1" de
functionaliteiten van v1 als `- CODE-NN - titel`. De controle gaat na dat elke functionaliteit van v1 bij precies één feature staat,
behalve die van de modules die niet meegaan.
"""
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

def _project():
    """Het meetpunt van de ontleding uit project.json naast dit script (naam, commit, datum)."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "project.json"), encoding="utf-8") as h:
        return json.load(h)


PROJECT = _project()


HIER = os.path.dirname(os.path.abspath(__file__))
ROADMAP = os.path.dirname(HIER)
V1 = os.path.join(os.path.dirname(ROADMAP), "v1")
MS = os.path.join(ROADMAP, "milestones")

# (map, titel, klaar als, modules van v1)
MILESTONES = [
    # VOORBEELD: vervang door de milestones van het project. Elke module van de ontleding die meegaat staat in precies één milestone.
    ("m01-fundament", "Het fundament",
     "een leeg systeem draait, iemand kan inloggen en uitrollen en de back-up werken",
     ["server", "identiteit"]),
    ("m02-voorbeeld", "Een voorbeeld",
     "de gebruiker in de nieuwe versie kan wat hij in de oude kon",
     ["voorbeeld"]),
    ("m03-overname", "De overname van de oude versie",
     "de kernmodules in de nieuwe versie draaien met de gegevens uit de oude",
     []),  # nieuw werk: geen module van de ontleding
]
NIET_MEE = []  # modules die volgens de afbakening niet meegaan

FUNC = re.compile(r"^# ([A-Z]{3})-(\d+)[a-z]? (.+)$", re.M)
modules = {}  # module -> dict(domein, code, functionaliteiten [(code, titel, groep)])
for p in sorted(glob.glob(os.path.join(V1, "modules", "*", "*", "functionaliteiten", "**", "*.md"), recursive=True)):
    rel = os.path.relpath(p, os.path.join(V1, "modules")).replace(os.sep, "/").split("/")
    dom, mod = rel[0], rel[1]
    tekst = open(p, encoding="utf-8").read()
    m = FUNC.search(tekst)
    if not m:
        continue
    if "**Verplaatst" in tekst and "- **Wat:**" not in tekst:
        continue  # alleen nog een verwijzing na een verplaatsing; telt niet mee, zoals in v1/scripts/index.py
    groep = rel[3] if len(rel) > 4 else ""
    d = modules.setdefault(mod, dict(domein=dom, code=m.group(1), functionaliteiten=[]))
    d["functionaliteiten"].append((f"{m.group(1)}-{int(m.group(2)):02d}", m.group(3).strip(), groep))
van = {}
for mp, titel, klaar, mods in MILESTONES:
    for x in mods:
        van[x] = mp
fouten = [f"module {x} staat in geen milestone" for x in modules if x not in van and x not in NIET_MEE]
fouten += [f"module {x} bestaat niet in v1" for x in list(van) + NIET_MEE if x not in modules]

if "--json" in sys.argv:
    per = defaultdict(list)
    for mod, d in modules.items():
        if mod in NIET_MEE:
            continue
        per[d["domein"]].append(dict(module=mod, code=d["code"], milestone=van[mod], map=f"milestones/{van[mod]}/{mod}",
                                     functionaliteiten=len(d["functionaliteiten"]), groepen=sorted({g for _, _, g in d["functionaliteiten"] if g})))
    print(json.dumps(per, ensure_ascii=False, indent=1))
    sys.exit(1 if fouten else 0)

# ---- features lezen
REGEL = re.compile(r"^- `?([A-Z]{3}-\d+)`? - (.+)$", re.M)
features = defaultdict(list)  # (milestone, module) -> [(bestand, titel, codes)]
waar = defaultdict(list)
for p in sorted(glob.glob(os.path.join(MS, "*", "*", "*.md"))):
    rel = os.path.relpath(p, MS).replace(os.sep, "/").split("/")
    t = open(p, encoding="utf-8").read()
    kop = re.search(r"^# Feature: (.+)$", t, re.M)
    if not kop:
        continue
    deel = t.split("## Vervangt uit v1", 1)
    blok = deel[1].split("\n## ", 1)[0] if len(deel) > 1 else ""
    codes = [c for c, _ in REGEL.findall(blok)]
    features[(rel[0], rel[1])].append((rel[2], kop.group(1).strip(), codes))
    for c in codes:
        waar[c].append("/".join(rel))
alle = {c: (mod, titel) for mod, d in modules.items() for c, titel, _ in d["functionaliteiten"]}
mee = {c for c, (mod, _) in alle.items() if mod not in NIET_MEE}
geen = sorted(c for c in mee if c not in waar)
dubbel = sorted(c for c in waar if len(waar[c]) > 1)
onbekend = sorted(c for c in waar if c not in alle)


def schrijf(pad, tekst):
    pad = os.path.join(ROADMAP, pad)
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w", encoding="utf-8") as h:
        h.write(tekst.rstrip() + "\n")


MEET = f"**Meetpunt van de ontleding:** commit `{PROJECT['commit'][:8]}` ({PROJECT['datum']}). Gemaakt met `scripts/milestones.py`."
uit = f"# Roadmap: de milestones\n\n> **Status:** {PROJECT.get('milestones_status', 'voorstel, nog door te nemen')}\n\n"
uit += "**Hoort bij:** [../roadmap.md](../roadmap.md). Dit is stap 6 van het plan van aanpak.\n\n" + MEET + "\n\n"
uit += "Een milestone is een bak met gerelateerde features, met een zin die zegt wanneer hij af is. Een feature staat onder een milestone en noemt de functionaliteiten van v1 die hij vervangt, als code met titel. De tasks komen in het gekozen takensysteem als het werk aan een feature begint.\n\n"
uit += "| # | Milestone | Klaar als | Modules van v1 | Features | Functionaliteiten van v1 |\n|---|---|---|---|---|---|\n"
tf = tc = 0
for i, (mp, titel, klaar, mods) in enumerate(MILESTONES, 1):
    nf = sum(len(features[(mp, x)]) for x in mods) + len(features[(mp, "nieuw")])
    nc = sum(len(c) for x in mods for _, _, c in features[(mp, x)])
    tf += nf
    tc += nc
    uit += f"| {i} | [{titel}]({mp}/{mp}.md) | {klaar[0].upper() + klaar[1:]} | {', '.join(mods) or 'geen: nieuw werk'} | {nf or ''} | {nc or ''} |\n"
    m = f"# Milestone {i}: {titel}\n\n> **Status:** gepland\n> **Klaar als:** {klaar}.\n\n**Hoort bij:** [../milestones.md](../milestones.md). {MEET}\n\n"
    for x in mods + (["nieuw"] if features[(mp, "nieuw")] else []):
        fs = features[(mp, x)]
        if x != "nieuw" and x not in modules:
            m += f"## Module {x}\n\nDeze module bestaat niet in de ontleding; zie de fouten in [../milestones.md](../milestones.md).\n\n"
            continue
        if x == "nieuw":
            m += "## Nieuw werk (geen module van v1)\n\n"
        else:
            m += f"## Module {x}\n\nIn v1: [{x}](../../../v1/modules/{modules[x]['domein']}/{x}/{x}.md), {len(modules[x]['functionaliteiten'])} functionaliteiten.\n\n"
        if fs:
            m += "| Feature | Functionaliteiten van v1 | Bestand |\n|---|---|---|\n" + "".join(f"| {t} | {len(c) or ''} | [{f}]({x}/{f}) |\n" for f, t, c in fs) + "\n"
        else:
            m += "Nog geen features.\n\n"
    if not mods and not features[(mp, "nieuw")]:
        m += "Nog geen features. Dit is nieuw werk dat niet uit een module van v1 komt.\n"
    schrijf(f"milestones/{mp}/{mp}.md", m)
uit += f"| | **Totaal** | | {sum(len(m[3]) for m in MILESTONES)} | **{tf}** | **{tc}** |\n\n"
uit += f"Niet in een milestone: {', '.join(NIET_MEE)} (de gegevens verhuizen mee, de functionaliteit niet; [../afbakening/afbakening.md](../afbakening/afbakening.md)).\n\n"
uit += "## Controle\n\n"
uit += f"- Functionaliteiten van v1 die meegaan: **{len(mee)}**. Bij precies één feature: **{len(mee) - len(geen) - len([c for c in dubbel if c in mee])}**.\n"
uit += f"- Bij geen feature: **{len(geen)}**. Bij meer dan één feature: **{len(dubbel)}**. Genoemd maar onbekend in v1: **{len(onbekend)}**.\n"
if fouten:
    uit += "- Fouten in de indeling: " + "; ".join(fouten) + "\n"
uit += "\nDe lijsten staan in [controle.md](controle.md).\n"
schrijf("milestones/milestones.md", uit)
c = "# Milestones: controle\n\n" + MEET + " Overzicht: [milestones.md](milestones.md).\n\n"
c += f"## Bij geen feature ({len(geen)})\n\n" + ("".join(f"- {x} - {alle[x][1]} (module {alle[x][0]})\n" for x in geen) or "Geen.\n")
c += f"\n## Bij meer dan één feature ({len(dubbel)})\n\n" + ("".join(f"- {x}: " + ", ".join(f"`{w}`" for w in waar[x]) + "\n" for x in dubbel) or "Geen.\n")
c += f"\n## Genoemd maar onbekend in v1 ({len(onbekend)})\n\n" + ("".join(f"- {x}: " + ", ".join(f"`{w}`" for w in waar[x]) + "\n" for x in onbekend) or "Geen.\n")
schrijf("milestones/controle.md", c)
print(f"{len(MILESTONES)} milestones, {tf} features, {len(mee)} functionaliteiten die meegaan, {len(geen)} bij geen feature, {len(dubbel)} dubbel, {len(onbekend)} onbekend, {len(fouten)} fouten")
for f in fouten:
    print("  " + f)
