#!/usr/bin/env python3
"""Controle van de geschreven modules tegen de repo van het portaal op het meetpunt.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/v1/scripts/controle.py <pad naar dzt-portal op het meetpunt>

Leest alleen in de repo van het portaal. Schrijft controle/controle.md met de uitkomst en een bestand per soort bevinding:

1. opbouw: elke module heeft een hoofdbestand en de map functionaliteiten/; lange bestanden.
2. vindplaatsen: elke `bestand:regel` in de modules wijst naar een bestaand bestand en een regel die bestaat.
3. routes: elke route uit de code staat in minstens één module.
4. tabellen: elke tabel uit de migraties staat in minstens één module.
5. achtergrondtaken: elke taak staat in minstens één module.
6. taal: komma voor "en", emoji's, e-mailadressen.

Een vindplaats die bestaat, is nog geen bewijs dat de bewering klopt: dat vraagt een lezer.
"""
import os
import re
import subprocess
import sys
from collections import defaultdict

REPO = os.path.abspath(os.path.expanduser(sys.argv[1]))
BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(BASIS, "modules")
LANG = 200  # regels; daarboven staat een bestand op de lijst om te bekijken

bestanden = [f for f in subprocess.run(["git", "-C", REPO, "ls-files"], check=True, capture_output=True, text=True).stdout.split("\n") if f]
bset = set(bestanden)
lengte = {}


def regels(f):
    if f not in lengte:
        try:
            with open(os.path.join(REPO, f), encoding="utf-8", errors="replace") as h:
                lengte[f] = h.read().count("\n") + 1
        except OSError:
            lengte[f] = 0
    return lengte[f]


docs = {}
for r, ds, fs in os.walk(MOD):
    for f in fs:
        if f.endswith(".md"):
            p = os.path.join(r, f)
            docs[os.path.relpath(p, BASIS)] = open(p, encoding="utf-8").read()


def module_van(pad):
    d = pad.split("/")
    return "/".join(d[1:3]) if len(d) > 3 else None


per_module = defaultdict(dict)
for pad, t in docs.items():
    mv = module_van(pad)
    if mv:
        per_module[mv][pad] = t
alles = "\n".join(t for mv in per_module.values() for t in mv.values())


def schrijf(naam, tekst):
    p = os.path.join(BASIS, "controle", naam)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as h:
        h.write(tekst.rstrip() + "\n")


KOP = "**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/controle.py`; overzicht in [controle.md](controle.md).\n\n"
som = []

# 1 opbouw
uit = "# Controle: opbouw van de modules\n\n" + KOP
fout = []
lang = []
for mv, ds in sorted(per_module.items()):
    naam = mv.split("/")[1]
    if f"modules/{mv}/{naam}.md" not in ds:
        fout.append(f"`{mv}`: het hoofdbestand `{naam}.md` ontbreekt")
    if not any("/functionaliteiten/" in p for p in ds):
        fout.append(f"`{mv}`: geen bestanden in `functionaliteiten/`")
    for p, t in ds.items():
        n = t.count("\n")
        if n > LANG:
            lang.append((n, p))
uit += f"Modules met bestanden: {len(per_module)}.\n\n## Ontbreekt\n\n" + ("".join(f"- {x}\n" for x in fout) or "Niets.\n")
uit += f"\n## Bestanden langer dan {LANG} regels\n\n" + ("| Regels | Bestand |\n|---|---|\n" + "".join(f"| {n} | `{p}` |\n" for n, p in sorted(lang, reverse=True)) if lang else "Geen.\n")
schrijf("opbouw.md", uit)
som.append(("[opbouw.md](opbouw.md)", "hoofdbestand en functionaliteiten per module; lange bestanden", f"{len(fout)} ontbreekt, {len(lang)} lang"))

# 2 vindplaatsen
VIND = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:mjs|js|sql|html|css|py|json|md|sh|yml|webmanifest)):(\d+)(?:-(\d+))?`")
n_ok = 0
mis = defaultdict(list)
opnaam = defaultdict(list)
for f in bestanden:
    opnaam[os.path.basename(f)].append(f)
for mv, ds in per_module.items():
    for p, t in ds.items():
        for m in VIND.finditer(t):
            f, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
            if f not in bset and len(opnaam.get(f, ())) == 1:
                f = opnaam[f][0]  # alleen de bestandsnaam genoemd en die is uniek in de repo
            if f not in bset:
                mis[mv].append(f"`{os.path.basename(p)}`: `{f}:{a}` (bestand bestaat niet)")
            elif max(a, b) > regels(f) or a < 1:
                mis[mv].append(f"`{os.path.basename(p)}`: `{m.group(0).strip('`')}` (het bestand heeft {regels(f)} regels)")
            else:
                n_ok += 1
n_mis = sum(len(v) for v in mis.values())
uit = "# Controle: vindplaatsen\n\n" + KOP + f"Vindplaatsen die naar een bestaand bestand en een bestaande regel wijzen: {n_ok}. Niet gevonden: {n_mis}.\n\nOf de bewering bij de vindplaats klopt, controleert dit script niet.\n"
for mv in sorted(mis):
    uit += f"\n## {mv}\n\n" + "".join(f"- {x}\n" for x in mis[mv])
schrijf("vindplaatsen.md", uit)
som.append(("[vindplaatsen.md](vindplaatsen.md)", "elke `bestand:regel` wijst naar een bestaande regel", f"{n_ok} goed, {n_mis} niet gevonden"))


def code(f):
    return f.endswith(".mjs") and "toets" not in os.path.basename(f) and not f.startswith(("migraties/", "docs/"))


def lees(f):
    try:
        with open(os.path.join(REPO, f), encoding="utf-8") as h:
            return h.read()
    except (OSError, UnicodeDecodeError):
        return ""


# 3 routes
ROUTE = re.compile(r"""(['"`])((?:GET|POST|PUT|PATCH|DELETE) /[^'"` ]*)\1\s*[(:]""")
routes = defaultdict(set)
for f in bestanden:
    if code(f):
        for m in ROUTE.finditer(lees(f)):
            routes[m.group(2)].add(f)
kaal = lambda s: re.sub(r"[?].*$", "", s)
gemist = sorted(r for r in routes if r not in alles and r.split(" ", 1)[1] not in alles)
uit = "# Controle: routes zonder module\n\n" + KOP + f"Routes in de code: {len(routes)}. Niet teruggevonden in een module: {len(gemist)}.\n\nGezocht is op de letterlijke tekst van de route, of op het pad alleen. Een route die anders is opgeschreven telt hier als gemist.\n\n"
per = defaultdict(list)
for r in gemist:
    for f in routes[r]:
        per[f].append(r)
for f in sorted(per):
    uit += f"\n## `{f}`\n\n" + "".join(f"- `{r}`\n" for r in sorted(per[f]))
schrijf("routes-zonder-module.md", uit)
som.append(("[routes-zonder-module.md](routes-zonder-module.md)", "elke route uit de code staat in een module", f"{len(routes) - len(gemist)} van {len(routes)}"))

# 4 tabellen
MAAK = re.compile(r"create\s+table\s+(?:if\s+not\s+exists\s+)?(?:public\.)?\"?([a-z_][a-z0-9_]*)\"?", re.I)
tabel = {}
for f in bestanden:
    if f.startswith("migraties/") and f.count("/") == 1 and f.endswith(".sql"):
        for m in MAAK.finditer(re.sub(r"--[^\n]*", "", lees(f))):
            tabel.setdefault(m.group(1).lower(), f)
gemist_t = sorted(t for t in tabel if f"`{t}`" not in alles)
uit = "# Controle: tabellen zonder module\n\n" + KOP + f"Tabellen in de migraties: {len(tabel)}. Niet teruggevonden in een module (als `naam` in code-opmaak): {len(gemist_t)}.\n\n"
uit += "| Tabel | Gemaakt in |\n|---|---|\n" + "".join(f"| `{t}` | `{tabel[t]}` |\n" for t in gemist_t) if gemist_t else uit + "Geen.\n"
schrijf("tabellen-zonder-module.md", uit)
som.append(("[tabellen-zonder-module.md](tabellen-zonder-module.md)", "elke tabel uit de migraties staat in een module", f"{len(tabel) - len(gemist_t)} van {len(tabel)}"))

# 5 taken
taken = {}
for f in bestanden:
    if code(f) and f != "achtergrond.mjs":  # daarin staan alleen de taken van de eigen zelftoets
        t = lees(f)
        for m in re.finditer(r"\belke\(\s*'([a-z0-9-]+)'", t):
            taken.setdefault(m.group(1), f"{f}:{t.count(chr(10), 0, m.start()) + 1}")
gemist_a = sorted(n for n in taken if f"`{n}`" not in alles)
uit = "# Controle: achtergrondtaken zonder module\n\n" + KOP + f"Taken in de code: {len(taken)}. Niet teruggevonden in een module: {len(gemist_a)}.\n\n"
uit += ("| Taak | Gestart in |\n|---|---|\n" + "".join(f"| `{n}` | `{taken[n]}` |\n" for n in gemist_a)) if gemist_a else "Geen.\n"
schrijf("achtergrondtaken-zonder-module.md", uit)
som.append(("[achtergrondtaken-zonder-module.md](achtergrondtaken-zonder-module.md)", "elke achtergrondtaak staat in een module", f"{len(taken) - len(gemist_a)} van {len(taken)}"))

# 6 taal
EMOJI = re.compile("[%s-%s%s-%s%s%s]" % tuple(chr(c) for c in (0x1F300, 0x1FAFF, 0x2600, 0x27BF, 0x2B1B, 0x2B1C)))
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}")
taal = []
for p, t in sorted(docs.items()):
    for i, l in enumerate(t.split("\n"), 1):
        kaal_l = re.sub(r"`[^`]*`|\*\"[^\"]*\"\*|\"[^\"]*\"", "", l)
        if ", en " in kaal_l:
            taal.append(f"`{p}:{i}`: komma voor \"en\"")
        if EMOJI.search(l):
            taal.append(f"`{p}:{i}`: emoji")
        if MAIL.search(kaal_l):
            taal.append(f"`{p}:{i}`: e-mailadres")
uit = "# Controle: taal en gegevens\n\n" + KOP + f"Bevindingen: {len(taal)}. Tekst in code-opmaak en citaten telt niet mee voor de komma en het e-mailadres.\n\n" + ("".join(f"- {x}\n" for x in taal) or "Geen.\n")
schrijf("taal.md", uit)
som.append(("[taal.md](taal.md)", "komma voor \"en\", emoji's, e-mailadressen", f"{len(taal)} bevindingen"))

uit = "# Controle van de modules\n\n**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/controle.py`.\n\n"
if os.path.exists(os.path.join(BASIS, "controle", "verkeerd-ingedeeld.md")):
    som.append(("[verkeerd-ingedeeld.md](verkeerd-ingedeeld.md)", "wat de schrijvers als verkeerd ingedeeld meldden", "meldingen, geen besluiten"))
if os.path.exists(os.path.join(BASIS, "controle", "indeling-nagelopen", "indeling-nagelopen.md")):
    som.append(("[indeling-nagelopen/](indeling-nagelopen/indeling-nagelopen.md)", "de meldingen over de indeling nagelopen, per soort", "besloten en doorgevoerd (Losseny, 21 december 2026)"))
if os.path.exists(os.path.join(BASIS, "controle", "tweede-lezer", "tweede-lezer.md")):
    som.append(("[tweede-lezer/](tweede-lezer/tweede-lezer.md)", "een tweede lezer: klopt de bewering bij een vindplaats (steekproef van 13 per domein)", "met de hand ingevuld; zie het bestand"))
uit += "Dit is een mechanische controle: tellen en zoeken. Hij zegt of iets genoemd wordt en of een vindplaats bestaat, niet of de beschrijving klopt.\n\n"
uit += f"Bestanden in `modules/`: {len(docs)}. Modules met bestanden: {len(per_module)}.\n\n| Controle | Wat | Uitkomst |\n|---|---|---|\n" + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in som)
schrijf("controle.md", uit)
print(f"{len(docs)} bestanden, {len(per_module)} modules")
for a, b, c in som:
    print(f"  {b}: {c}")
