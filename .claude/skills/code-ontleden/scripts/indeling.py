#!/usr/bin/env python3
"""De indeling van de repo (v1) in modules, als één bron.

Gebruik (vanuit de map waar de documentatie staat):

    python3 -I <map van het project>/scripts/indeling.py <pad naar de kopie op het meetpunt>

Schrijft aanpak/indeling.md, modules/modules.md en per domein modules/<domein>/<domein>.md. Controleert dat elke map en elk
bestand van de repo bij precies één module hoort en meldt wat niet of dubbel is toegewezen. Met --json als tweede argument
drukt het alleen de lijst van modules af (voor het verdelen van het werk).

De toewijzing zelf staat hieronder in DOMEINEN. Een wijziging in de indeling is een wijziging in dit bestand.
"""
import json
import os
import subprocess
import sys

def _project():
    """De gegevens van het meetpunt uit project.json naast dit script (naam, branch, commit, datum, basis)."""
    import json as _j, os as _o
    with open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "project.json"), encoding="utf-8") as h:
        return _j.load(h)


PROJECT = _project()  # ook "indeling_status": de regel onder de titel van aanpak/indeling.md
MEETPUNT = f"`{PROJECT['naam']}`, branch `{PROJECT['branch']}`, commit `{PROJECT['commit'][:8]}` ({PROJECT['datum']})"


REPO = os.path.abspath(os.path.expanduser(sys.argv[1]))
BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REST = "rest"


def m(naam, code, wat, mappen=(), bestanden=(), delen=None, let_op=""):
    return dict(naam=naam, code=code, wat=wat, mappen=list(mappen), bestanden=list(bestanden), delen=delen or {}, let_op=let_op)


# AANPASSEN PER PROJECT: dit is de toewijzing. Elke map en elk bestand van de repo staat bij precies één module.
#   m(naam, code, wat, mappen=[...], bestanden=[...], delen={...}, let_op="...")
#   - naam: de mapnaam van de module (kleine letters, streepjes); code: drie hoofdletters, uniek
#   - mappen: hele mappen op het hoogste niveau van de repo; bestanden: losse bestanden in de hoofdmap
#   - delen: een map die over meer modules is verdeeld: {"map": ["bestand", ...]} of {"map": REST} voor "al het overige"
#     (hooguit één module per map krijgt REST)
#   - let_op: wat de schrijver van de module moet weten (gedeelde bestanden, wat niet over te nemen)
DOMEINEN = [
    ("platform", "Platform", [
        m("server", "SRV", "de server en de router", bestanden=["server.mjs", "package.json"],
          let_op="Bevat routes van andere modules; beschrijf hier de server zelf."),
        m("uitrol", "UIT", "starten, uitrollen en back-up", delen={"scripts": REST}),
    ]),
    ("voorbeeld-domein", "Voorbeelddomein", [
        m("voorbeeld", "VBD", "wat deze module voor de gebruiker doet", mappen=["voorbeeld"], delen={"scripts": ["voorbeeld.mjs"]}),
    ]),
]

MODULES = [dict(x, domein=d, domeintitel=t, map=f"modules/{d}/{x['naam']}") for d, t, ms in DOMEINEN for x in ms]

# ---------------------------------------------------------------- controle tegen de repo
bestanden = subprocess.run(["git", "-C", REPO, "ls-files"], check=True, capture_output=True, text=True).stdout.split("\n")
bestanden = [f for f in bestanden if f]
eigenaar = {f: [] for f in bestanden}
fouten = []
for x in MODULES:
    for d in x["mappen"]:
        hit = [f for f in bestanden if f.startswith(d + "/")]
        if not hit:
            fouten.append(f"{x['naam']}: map {d}/ bestaat niet")
        for f in hit:
            eigenaar[f].append(x["naam"])
    for f in x["bestanden"]:
        if f not in eigenaar:
            fouten.append(f"{x['naam']}: bestand {f} bestaat niet")
        else:
            eigenaar[f].append(x["naam"])
    for d, lijst in x["delen"].items():
        if lijst == REST:
            continue
        for b in lijst:
            f = f"{d}/{b}"
            if f not in eigenaar:
                fouten.append(f"{x['naam']}: bestand {f} bestaat niet")
            else:
                eigenaar[f].append(x["naam"])
for x in MODULES:
    for d, lijst in x["delen"].items():
        if lijst == REST:
            x["delen_rest"] = sorted(f for f in bestanden if f.startswith(d + "/") and not eigenaar[f])
            for f in x["delen_rest"]:
                eigenaar[f].append(x["naam"])
for f, wie in eigenaar.items():
    if len(wie) != 1:
        fouten.append(f"{f}: {'niet toegewezen' if not wie else 'dubbel: ' + ', '.join(wie)}")
codes = [x["code"] for x in MODULES]
fouten += [f"code {c} is dubbel" for c in set(codes) if codes.count(c) > 1]

if len(sys.argv) > 2 and sys.argv[2] == "--json":
    for x in MODULES:
        x["klaar"] = os.path.exists(os.path.join(BASIS, x["map"], x["naam"] + ".md"))
    print(json.dumps(MODULES, ensure_ascii=False))
    sys.exit(1 if fouten else 0)


def kode(lijst):
    return ", ".join(f"`{n}`" for n in lijst)


def schrijf(pad, tekst):
    pad = os.path.join(BASIS, pad)
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w", encoding="utf-8") as h:
        h.write(tekst.rstrip() + "\n")


def stand(x):
    hoofd = os.path.join(BASIS, x["map"], x["naam"] + ".md")
    if not os.path.exists(hoofd):
        return "niet gestart", 0
    n = len([f for f in os.listdir(os.path.join(BASIS, x["map"], "functionaliteiten")) if f.endswith(".md")]) if os.path.isdir(os.path.join(BASIS, x["map"], "functionaliteiten")) else 0
    n += sum(len([f for f in fs if f.endswith(".md")]) for r, ds, fs in os.walk(os.path.join(BASIS, x["map"], "functionaliteiten")) if r != os.path.join(BASIS, x["map"], "functionaliteiten"))
    return "geschreven", n


# aanpak/indeling.md
uit = f"""# Indeling: van mappen en bestanden naar modules

> **Status:** {PROJECT.get("indeling_status", "voorstel, nog niet besloten")}

**Meetpunt:** {MEETPUNT}.

**Waarom dit bestand bestaat:** een functionaliteit loopt vaak over meer dan één map van de repo. Dit bestand verdeelt elke map en
elk bestand over precies één module, zodat niets twee keer en niets nul keer wordt beschreven.

**Hoe gemaakt:** met `scripts/indeling.py`; de toewijzing staat in dat script. Wat bij het schrijven van een module verkeerd blijkt
te staan, wordt in het script verplaatst na een besluit.

**Controle:** het script vergelijkt de toewijzing met alle bestanden van de repo op het meetpunt.
"""
uit += f"Uitkomst: {len(bestanden)} bestanden, {len(MODULES)} modules in {len(DOMEINEN)} domeinen, "
uit += ("alles precies één keer toegewezen.\n" if not fouten else f"**{len(fouten)} fouten**:\n\n" + "".join(f"- {f}\n" for f in fouten))
for d, t, ms in DOMEINEN:
    uit += f"\n## {t}\n\nMap: `modules/{d}/`\n\n| Module | Code | Wat | Mappen van de repo | Losse bestanden |\n|---|---|---|---|---|\n"
    for x in ms:
        mp = [n + "/" for n in x["mappen"]] + [n + "/ (deel)" for n in x["delen"]]
        uit += f"| `{x['naam']}` | {x['code']} | {x['wat']} | {kode(mp)} | {kode(x['bestanden'])} |\n"
uit += "\n## Verdeelde mappen\n\nDeze mappen van de repo zijn per bestand over modules verdeeld: een map die te groot is voor één module of waarvan de bestanden bij verschillende modules horen.\n"
for d in sorted({d for x in MODULES for d in x["delen"]}):
    uit += f"\n### `{d}/`\n\n| Module | Bestanden |\n|---|---|\n"
    for x in MODULES:
        if d in x["delen"]:
            lijst = x.get("delen_rest") if x["delen"][d] == REST else [f"{d}/{b}" for b in x["delen"][d]]
            uit += f"| `{x['naam']}` | {kode(n.split('/', 1)[1] for n in lijst)} |\n"
uit += "\n## Aandachtspunten per module\n\n" + "".join(f"- `{x['naam']}`: {x['let_op']}\n" for x in MODULES if x["let_op"])
schrijf("aanpak/indeling.md", uit)

# modules/modules.md en de domeinbestanden
uit = f"# Modules van {PROJECT['naam']}\n\n**Meetpunt:** {MEETPUNT}.\n\n"
uit += "Een map per domein, daarin een map per module. De opbouw van een module staat in [../aanpak/sjabloon-module.md](../aanpak/sjabloon-module.md), de toewijzing van de repo in [../aanpak/indeling.md](../aanpak/indeling.md). Deze lijst is gemaakt met `scripts/indeling.py`.\n\n"
uit += "| Domein | Module | Code | Wat | Stand | Functionaliteiten |\n|---|---|---|---|---|---|\n"
totaal = 0
for d, t, ms in DOMEINEN:
    dom = f"# {t}\n\nDomein van [de modules](../modules.md).\n\n| Module | Code | Wat | Stand | Functionaliteiten |\n|---|---|---|---|---|\n"
    for x in ms:
        x2 = next(y for y in MODULES if y["naam"] == x["naam"])
        s, n = stand(x2)
        totaal += n
        link = f"[{x['naam']}]({d}/{x['naam']}/{x['naam']}.md)" if s == "geschreven" else x["naam"]
        uit += f"| [{t}]({d}/{d}.md) | {link} | {x['code']} | {x['wat']} | {s} | {n or ''} |\n"
        link = f"[{x['naam']}]({x['naam']}/{x['naam']}.md)" if s == "geschreven" else x["naam"]
        dom += f"| {link} | {x['code']} | {x['wat']} | {s} | {n or ''} |\n"
    schrijf(f"modules/{d}/{d}.md", dom)
uit += f"\nFunctionaliteiten in geschreven modules: {totaal}.\n"
schrijf("modules/modules.md", uit)

print(f"{len(bestanden)} bestanden, {len(MODULES)} modules, {len(DOMEINEN)} domeinen, {totaal} functionaliteiten geschreven, {len(fouten)} fouten")
for f in fouten[:40]:
    print("  " + f)
sys.exit(1 if fouten else 0)
