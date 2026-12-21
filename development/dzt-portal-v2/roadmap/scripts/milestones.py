#!/usr/bin/env python3
"""De milestones van de roadmap van v2: de indeling, de overzichten en de controle.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/roadmap/scripts/milestones.py            # overzichten en controle
    python3 -I development/dzt-portal-v2/roadmap/scripts/milestones.py --json     # de werklijst per domein, voor de schrijvers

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

HIER = os.path.dirname(os.path.abspath(__file__))
ROADMAP = os.path.dirname(HIER)
V1 = os.path.join(os.path.dirname(ROADMAP), "v1")
MS = os.path.join(ROADMAP, "milestones")

# (map, titel, klaar als, modules van v1)
MILESTONES = [
    ("m01-fundament", "Het fundament",
     "een leeg portaal draait op de eigen server, iemand kan inloggen en ziet een menu dat bij zijn rol past, een achtergrondtaak draait en uitrollen, terugrollen en de back-up werken",
     ["server", "identiteit", "achtergrond-en-ai", "geheimen-en-koppelingen", "uitrol-en-bewaking", "toetsen-en-poorten", "datamodel", "schil"]),
    ("m02-klanten-en-projecten", "Klanten en projecten",
     "het team in v2 klanten, contactpersonen, projecten en projecttaken kan bekijken en bijhouden",
     ["klanten", "projecten"]),
    ("m03-uren", "Uren",
     "het team zijn uren in v2 schrijft, indient en laat goedkeuren",
     ["uren"]),
    ("m04-service", "Service",
     "een ticket in v2 binnenkomt, wordt opgepakt en afgehandeld, ook vanuit de supportmail",
     ["service", "werk-scherm"]),
    ("m05-facturen", "Facturen",
     "een factuur in v2 wordt gemaakt uit uren en offertes, met doorlopende nummers en naar de klant gaat",
     ["facturen"]),
    ("m06-home-en-koppeling", "Home, zoeken en de koppeling voor agents",
     "het team in v2 begint op Home, kan zoeken en meldingen ziet; een agent met een rol kan via de koppeling lezen en schrijven wat die rol mag",
     ["home", "zoeken-en-inbox", "uren-mcp"]),
    ("m07-overname-kern", "De overname van v1: de kern",
     "de kernmodules in v2 draaien met de gegevens uit v1 en in v1 uit staan",
     []),
    ("m08-rond-uren", "Rond de uren: ritten, declaraties, verlof en payroll",
     "ritten, bonnen, verlof en de uren voor het salarisbureau in v2 lopen",
     ["ritten-en-reiskosten", "declaraties", "verlof", "payroll"]),
    ("m09-rond-projecten", "Rond de projecten: documenten, uitvoering en verslagen",
     "de documentatie, de uitvoering en de verslagen van een project in v2 staan",
     ["project-documenten", "project-uitvoering", "verslag-en-opnames"]),
    ("m10-mijn-dzt", "Mijn DZT, Care en de telefoon",
     "een klant in Mijn DZT van v2 inlogt en ziet wat hij in v1 zag; Care en wie belt er lopen in v2",
     ["klantportaal", "care", "rinkel"]),
    ("m11-sales", "Sales",
     "kansen, offertes, orders en inkooporders in v2 lopen",
     ["kansen", "offertes", "orders-en-po"]),
    ("m12-geld", "Geld",
     "bank, AMEX, inkoopfacturen en het bedrijfsoverzicht in v2 lopen",
     ["bank-en-amex", "inkoop", "bedrijf"]),
    ("m13-mail", "Mail",
     "DZT Mail in v2 de mailboxen leest, weegt, concepten klaarzet en mail tot werk maakt",
     ["mail-kern", "mail-weging-en-concepten", "mail-naar-werk", "gedeeld-uit-whatsapp"]),
    ("m14-chat", "Chat en teambord",
     "het team in v2 chat op het niveau dat in de roadmap is afgesproken en het teambord werkt",
     ["chat-en-teambord"]),
    ("m15-dag-en-assistent", "De dag, het Kantoor en de assistent",
     "de schermen van Command in het algemene portaal staan, de admin-agent het Kantoor heeft opgevolgd en notities, regels en ketens in v2 lopen",
     ["command", "vandaag-en-dag", "kantoor-motor", "kantoor-hulp", "assistent-en-gesprek", "notities", "regels-en-ketens", "werknemers-en-locatie"]),
    ("m16-team-en-leren", "Team en leren",
     "profiel, team, Learning, HR en de securitybot in v2 lopen",
     ["profiel-en-team", "learning", "hr-en-offboarding", "beveiliging"]),
    ("m17-marketing-en-eigenaar", "Marketing en de onderdelen van de eigenaar",
     "marketing, de Content Hub en de onderdelen die alleen van de eigenaar zijn in v2 staan, afgeschermd met rollen en rechten",
     ["marketing-en-content", "prive"]),
    ("m18-ontwikkelportaal", "Het ontwikkelportaal",
     "release notes en feedback in het ontwikkelportaal staan en milestones, features en tasks daar worden bijgehouden in plaats van in GitHub Projects",
     ["samenwerking"]),
]
NIET_MEE = ["harvest-en-overstap", "notion-archief"]  # afbakening: de gegevens verhuizen mee, de functionaliteit niet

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


MEET = "**Meetpunt van v1:** commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/milestones.py`."
uit = "# Roadmap: de milestones\n\n> **Status:** besloten (Losseny, 21 december 2026: *\"nee akkoord\"* op de vraag of er iets anders moest); het voorstel is van Claude en de features zijn geschreven door twaalf schrijvers (AI-agents, model Opus)\n\n"
uit += "**Hoort bij:** [../roadmap.md](../roadmap.md). Dit is stap 6 van het plan van aanpak.\n\n" + MEET + "\n\n"
uit += "Een milestone is een bak met gerelateerde features, met een zin die zegt wanneer hij af is. Een feature staat onder een milestone en noemt de functionaliteiten van v1 die hij vervangt, als code met titel ([../uitgangspunten.md](../uitgangspunten.md), besluiten 9 en 10). De tasks komen in GitHub Projects als het werk aan een feature begint (besluit 11).\n\n"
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
