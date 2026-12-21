#!/usr/bin/env python3
"""Kale inventaris van het project, als basis voor de documentatie van v2.

Gebruik (vanuit de map waar de documentatie staat):

    python3 -I <map van het project>/scripts/inventaris.py <pad naar de kopie op het meetpunt> 32aa05d1

Het script leest alleen. Het weigert als de repo niet op de opgegeven commit staat of als er
gewijzigde bestanden zijn, zodat de uitkomst altijd bij één commit hoort. De uitvoer komt in
<map van het project>/inventaris/. Alles is tellen en zoeken op vaste patronen: wat een
patroon mist, staat er niet in. De patronen staan per lijst in de kop van het bestand.
"""
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

if len(sys.argv) != 3:
    sys.exit("gebruik: inventaris.py <pad naar de kopie> <commit>")
REPO = os.path.abspath(os.path.expanduser(sys.argv[1]))
COMMIT = sys.argv[2]
UIT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "inventaris")


def _branch():
    """De branch uit project.json: een kopie op een losse commit heeft zelf geen branch."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "project.json"), encoding="utf-8") as h:
        return json.load(h)["branch"]


def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], check=True, capture_output=True, text=True).stdout


HEAD = git("rev-parse", "HEAD").strip()
if not HEAD.startswith(COMMIT):
    sys.exit(f"de repo staat op {HEAD[:8]}, niet op {COMMIT}")
if git("status", "--porcelain", "--untracked-files=no").strip():
    sys.exit("er zijn gewijzigde bestanden in de repo; de inventaris hoort bij een schone commit")
BRANCH = git("branch", "--show-current").strip() or _branch()
DATUM = git("log", "-1", "--format=%ad", "--date=format:%Y-%m-%d %H:%M").strip()
BESTANDEN = [f for f in git("ls-files").splitlines() if f]

_cache = {}


def lees(f):
    if f not in _cache:
        try:
            with open(os.path.join(REPO, f), encoding="utf-8") as h:
                _cache[f] = h.read()
        except (UnicodeDecodeError, FileNotFoundError):
            _cache[f] = ""
    return _cache[f]


def module(f):
    return f.split("/")[0] if "/" in f else "(root)"


def is_toets(f):
    return "toets" in os.path.basename(f) or "/fixtures/" in f


CODE = [f for f in BESTANDEN if f.endswith((".mjs", ".js")) and not f.startswith(("migraties/", "docs/"))]
SERVERCODE = [f for f in CODE if f.endswith(".mjs") and not is_toets(f)]
MIGRATIES = sorted(
    (f for f in BESTANDEN if f.startswith("migraties/") and f.count("/") == 1 and f.endswith(".sql")),
    key=lambda f: (int(re.match(r"migraties/(\d+)", f).group(1)) if re.match(r"migraties/(\d+)", f) else 0, f),
)


def kop(titel, patroon):
    return (
        f"# {titel}\n\n"
        f"**Meetpunt:** `{os.path.basename(REPO)}`, branch `{BRANCH}`, commit `{HEAD[:8]}` ({DATUM}).\n\n"
        f"**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. {patroon}\n\n"
        "**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het "
        "patroon: wat anders is geschreven, ontbreekt `[onbekend]`.\n\n"
    )


def schrijf(naam, tekst):
    pad = os.path.join(UIT, naam)
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w", encoding="utf-8") as h:
        h.write(tekst.rstrip() + "\n")


def regel_van(tekst, pos):
    return tekst.count("\n", 0, pos) + 1


# ---------------------------------------------------------------- routes
ROUTE = re.compile(r"""(async\s+)?(['"`])((?:GET|POST|PUT|PATCH|DELETE) /[^'"` ]*)\2(\s*[(:])?""")
route_def = []  # (sleutel, bestand, regel)
route_ref = defaultdict(set)
for f in SERVERCODE:
    t = lees(f)
    for m in ROUTE.finditer(t):
        if m.group(4):
            route_def.append((m.group(3), f, regel_van(t, m.start())))
        else:
            route_ref[m.group(3)].add(f)

per_bestand = defaultdict(list)
for s, f, r in route_def:
    per_bestand[f].append((r, s))
ROUTE_PATROON = (
    "Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. "
    "Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`)."
)


def mapnaam(mod):
    return "hoofdmap" if mod == "(root)" else mod


per_map = defaultdict(list)
for f in per_bestand:
    per_map[module(f)].append(f)
uit = kop("Routes", ROUTE_PATROON + " Per map van de repo staat er één bestand in deze map; de losse bestanden in de hoofdmap staan in `hoofdmap.md`.")
uit += f"Aantal gevonden routes: **{len(route_def)}** in {len(per_bestand)} bestanden.\n\n"
uit += "| Map | Lijst | Bestanden met routes | Routes |\n|---|---|---|---|\n"
for mod in sorted(per_map, key=mapnaam):
    n = sum(len(per_bestand[f]) for f in per_map[mod])
    uit += f"| {mod} | [{mapnaam(mod)}.md]({mapnaam(mod)}.md) | {len(per_map[mod])} | {n} |\n"
schrijf("routes/routes.md", uit)
for mod in per_map:
    uit = kop(f"Routes: {mod}", ROUTE_PATROON) + "Overzicht van alle mappen: [routes.md](routes.md).\n"
    for f in sorted(per_map[mod]):
        uit += f"\n## `{f}`\n\n"
        for r, s in sorted(per_bestand[f]):
            uit += f"- `{s}` (regel {r})\n"
    schrijf(f"routes/{mapnaam(mod)}.md", uit)

# ---------------------------------------------------------------- tabellen
MAAK = re.compile(r"create\s+table\s+(?:if\s+not\s+exists\s+)?(?:public\.)?\"?([a-z_][a-z0-9_]*)\"?", re.I)
WEG = re.compile(r"drop\s+table\s+(?:if\s+exists\s+)?(?:public\.)?\"?([a-z_][a-z0-9_]*)\"?", re.I)
HERNOEM = re.compile(r"alter\s+table\s+(?:if\s+exists\s+)?(?:public\.)?([a-z_][a-z0-9_]*)\s+rename\s+to\s+([a-z_][a-z0-9_]*)", re.I)
tabel = {}  # naam -> eerste migratie
weg = defaultdict(list)
hernoemd = []
for f in MIGRATIES:
    t = re.sub(r"--[^\n]*", "", lees(f))
    for m in MAAK.finditer(t):
        tabel.setdefault(m.group(1).lower(), f)
    for m in WEG.finditer(t):
        weg[m.group(1).lower()].append(f)
    for m in HERNOEM.finditer(t):
        hernoemd.append((m.group(1).lower(), m.group(2).lower(), f))
        tabel.setdefault(m.group(2).lower(), f)

SQLWOORD = re.compile(r"\b(?:FROM|JOIN|INTO|UPDATE|ONLY)\s+(?:public\.)?([a-z_][a-z0-9_]*)\b")
gebruik = defaultdict(set)
for f in SERVERCODE:
    for m in SQLWOORD.finditer(lees(f)):
        if m.group(1) in tabel:
            gebruik[m.group(1)].add(f)

uit = kop(
    "Tabellen",
    "Tabel: `CREATE TABLE` in `migraties/*.sql` (zonder `migraties/terug/`). Gebruik: `FROM`, `JOIN`, `INTO`, `UPDATE` "
    "of `ONLY` in hoofdletters, gevolgd door de tabelnaam, in een `.mjs`-bestand dat geen toets is. "
    "Een tabel zonder gebruik kan dus ook anders worden aangesproken (kleine letters, een opgebouwde naam, een view).",
)
uit += f"Aantal tabellen: **{len(tabel)}**. Later verwijderd (`DROP TABLE`): {len(weg)}. Hernoemd: {len(hernoemd)}.\n\n"
uit += "| Tabel | Gemaakt in | Modules die hem gebruiken | Bestanden | Opmerking |\n|---|---|---|---|---|\n"
for n in sorted(tabel):
    mods = sorted({module(f) for f in gebruik[n]})
    opm = []
    if n in weg:
        opm.append("DROP in " + ", ".join(f"`{os.path.basename(x)}`" for x in weg[n]))
    for a, b, f in hernoemd:
        if n == a:
            opm.append(f"hernoemd naar `{b}` in `{os.path.basename(f)}`")
        if n == b:
            opm.append(f"heette `{a}`")
    if not gebruik[n]:
        opm.append("geen gebruik gevonden")
    uit += f"| `{n}` | `{os.path.basename(tabel[n])}` | {', '.join(mods)} | {len(gebruik[n])} | {'; '.join(opm)} |\n"
uit += "\nWelke bestanden een tabel gebruiken: [gebruik-per-tabel.md](gebruik-per-tabel.md).\n"
schrijf("tabellen/tabellen.md", uit)
uit = kop("Tabellen: gebruik per tabel, met bestanden", "Zelfde patroon als [tabellen.md](tabellen.md).")
for n in sorted(tabel):
    if gebruik[n]:
        uit += f"- `{n}`: " + ", ".join(f"`{f}`" for f in sorted(gebruik[n])) + "\n"
schrijf("tabellen/gebruik-per-tabel.md", uit)

tabel_per_module = defaultdict(set)
for n, fs in gebruik.items():
    for f in fs:
        tabel_per_module[module(f)].add(n)

# ---------------------------------------------------------------- achtergrondtaken
soort = {}
m = re.search(r"export const SOORT = \{(.*?)\n\};", lees("achtergrond.mjs"), re.S)
if m:
    for k, v in re.findall(r"'?([a-z][a-z0-9-]*)'?:\s*'(ai|regel)'", m.group(1)):
        soort[k] = v
ELKE = re.compile(r"\belke\(\s*'([a-z0-9-]+)'\s*,\s*([^,]+),")
taken = []
for f in SERVERCODE:
    t = lees(f)
    for m in ELKE.finditer(t):
        taken.append((m.group(1), f, regel_van(t, m.start()), m.group(2).strip()))
uit = kop(
    "Achtergrondtaken",
    "Patroon: `elke('naam', interval, ronde)` in een `.mjs`-bestand dat geen toets is. De soort (regel of AI) komt uit "
    "de lijst `SOORT` in `achtergrond.mjs`. Het interval is de tekst uit de code (milliseconden), niet uitgerekend.",
)
namen = {t[0] for t in taken}
uit += f"Aantal aanroepen van `elke`: **{len(taken)}** ({len(namen)} namen). In `SOORT`: {len(soort)} namen.\n\n"
uit += "| Taak | Soort | Interval (code) | Waar gestart |\n|---|---|---|---|\n"
for n, f, r, i in sorted(taken):
    uit += f"| `{n}` | {soort.get(n, '[onbekend]')} | `{i}` | `{f}:{r}` |\n"
rest = sorted(set(soort) - namen)
if rest:
    uit += "\n## In `SOORT`, maar geen aanroep van `elke` gevonden\n\n"
    uit += "Deze namen staan in de lijst zonder eigen timer met dit patroon (bijvoorbeeld gestart vanuit een andere ronde).\n\n"
    uit += "".join(f"- `{n}` ({soort[n]})\n" for n in rest)
schrijf("achtergrondtaken.md", uit)

# ---------------------------------------------------------------- vlaggen
vlag_mig = {}
vlag_mig_alle = defaultdict(list)
for f in MIGRATIES:
    t = lees(f)
    for blok in re.findall(r"insert\s+into\s+feature_flag\b(.*?);[ \t]*(?:\n|$)", t, re.I | re.S):
        for sleutel, aan in re.findall(r"\(\s*'([^']+)'\s*,\s*(true|false)", blok, re.I):
            vlag_mig.setdefault(sleutel, (aan.lower(), f))
            vlag_mig_alle[sleutel].append(f)
vlag_wijzig = [f for f in MIGRATIES if re.search(r"(update|delete\s+from)\s+feature_flag", lees(f), re.I)]
vlag_code = defaultdict(set)
CONST = {}
for f in SERVERCODE:
    t = lees(f)
    for naam, waarde in re.findall(r"\b([A-Z_]*VLAG[A-Z_]*|SCHADUW|STORING|[A-Z_]+_SCHRIJF)\s*=\s*'([a-z0-9_.:-]+)'", t):
        CONST[(f, naam)] = waarde
        vlag_code[waarde].add(f)
    for waarde in re.findall(r"\bvlag\(\s*\w+\s*,\s*'([^']+)'", t):
        vlag_code[waarde].add(f)
alle = sorted(set(vlag_mig) | set(vlag_code))
uit = kop(
    "Feature flags",
    "Uit de migraties: de rijen van `INSERT INTO feature_flag` (sleutel en beginwaarde). Uit de code: "
    "`vlag(db, 'sleutel')` en constanten met `VLAG` in de naam. De beginwaarde is die van de eerste migratie; "
    "de stand in productie staat in de database en is hier `[onbekend]`.",
)
uit += f"Aantal sleutels: **{len(alle)}** ({len(vlag_mig)} uit migraties, {len(vlag_code)} uit code).\n\n"
uit += "| Sleutel | Begin (migratie) | Migratie | Modules in code |\n|---|---|---|---|\n"
for s in alle:
    b, f = vlag_mig.get(s, ("[onbekend]", ""))
    mods = ", ".join(sorted({module(x) for x in vlag_code.get(s, ())}))
    uit += f"| `{s}` | {b} | {'`' + os.path.basename(f) + '`' if f else 'geen rij gevonden'} | {mods or 'niet gevonden in code'} |\n"
uit += "\n## Migraties die een flag later wijzigen of weghalen\n\n"
uit += "".join(f"- `{os.path.basename(f)}`\n" for f in vlag_wijzig) or "Geen gevonden.\n"
schrijf("vlaggen.md", uit)

# ---------------------------------------------------------------- rechten
recht = defaultdict(lambda: defaultdict(list))  # permissie -> rol -> migraties
raakt = []
for f in MIGRATIES:
    t = lees(f)
    if re.search(r"rol_permissie", t):
        raakt.append(f)
    for blok in re.findall(r"insert\s+into\s+rol_permissie\b(.*?);[ \t]*(?:\n|$)", t, re.I | re.S):
        for rol, perm in re.findall(r"\(\s*'([a-z]+)'\s*,\s*'([a-z0-9_.]+)'\s*\)", blok):
            recht[perm][rol].append(f)
anders = [f for f in raakt if re.search(r"(delete\s+from|update)\s+rol_permissie|insert\s+into\s+rol_permissie[^;]*select", lees(f), re.I | re.S)]
recht_code = defaultdict(set)
for f in SERVERCODE + [x for x in CODE if x.endswith(".js") and not is_toets(x)]:
    t = lees(f)
    for p in recht:
        if f"'{p}'" in t:
            recht_code[p].add(f)
rollen = sorted({r for p in recht.values() for r in p})
uit = kop(
    "Rechten per rol",
    "Uit de migraties: rijen `('rol', 'permissie')` in `INSERT INTO rol_permissie`. Gebruik in code: de naam van de "
    "permissie tussen enkele aanhalingstekens. Een kruis betekent: ooit met een losse rij toegekend. "
    "Rechten die met `INSERT ... SELECT` zijn gekopieerd of later met `DELETE` of `UPDATE` zijn veranderd, ziet het "
    "script niet; die migraties staan onderaan. De stand in productie is hier dus `[onbekend]`.",
)
uit += f"Aantal permissies: **{len(recht)}**. Rollen met een losse rij: {', '.join(rollen)}.\n\n"
uit += "| Permissie | " + " | ".join(rollen) + " | Modules in code |\n|---|" + "---|" * (len(rollen) + 1) + "\n"
for p in sorted(recht):
    mods = ", ".join(sorted({module(x) for x in recht_code[p]}))
    uit += f"| `{p}` | " + " | ".join("x" if r in recht[p] else "" for r in rollen) + f" | {mods or 'niet gevonden'} |\n"
uit += f"\n## Migraties die `rol_permissie` raken ({len(raakt)})\n\n"
uit += "".join(f"- `{os.path.basename(f)}`" + (" (kopieert, wijzigt of verwijdert rechten)" if f in anders else "") + "\n" for f in raakt)
schrijf("rechten.md", uit)

# ---------------------------------------------------------------- schermen
server = lees("server.mjs")
statisch = re.findall(r"'(/[^']*)':\s*\[\s*'([^']+)'\s*,\s*'([^']+)'", server)
html = [f for f in BESTANDEN if f.endswith(".html") and not f.startswith("docs/")]
sw = [f for f in BESTANDEN if re.search(r"(^|/)(sw|schilwerker)\.js$", f)]
manifest = [f for f in BESTANDEN if f.endswith((".webmanifest", "manifest.json"))]
uit = kop(
    "Schermen en statische bestanden",
    "Pagina's: alle `.html`-bestanden buiten `docs/`. Paden: de vorm `'/pad': ['bestand', 'type']` in `server.mjs` "
    "(de tabel `STATISCH` en soortgenoten). Wie een pad mag openen (host en rol) staat hier niet; dat hoort bij de "
    "doorsnede over inloggen en rechten.",
)
uit += f"Pagina's: **{len(html)}**. Paden in `server.mjs`: **{len(statisch)}**. Service workers: {len(sw)}. Manifesten: {len(manifest)}.\n\n"
uit += "## Pagina's\n\n| Module | Bestand | Paden die het serveren |\n|---|---|---|\n"
for f in sorted(html, key=lambda f: (module(f), f)):
    paden = ", ".join(f"`{p}`" for p, b, _ in statisch if b == f)
    uit += f"| {module(f)} | `{f}` | {paden or 'geen pad gevonden in `server.mjs`'} |\n"
uit += "\n## Service workers en manifesten\n\n" + "".join(f"- `{f}`\n" for f in sorted(sw + manifest))
uit += "\n## Alle paden\n\n| Pad | Bestand | Module | Type |\n|---|---|---|---|\n"
for p, b, ty in sorted(statisch):
    uit += f"| `{p}` | `{b}` | {module(b)} | {ty.split(';')[0]} |\n"
schrijf("schermen.md", uit)

# ---------------------------------------------------------------- mcp
tools = []
for f in SERVERCODE:
    t = lees(f)
    for m in re.finditer(r"registerTool\(\s*'([a-z0-9_]+)'", t):
        tools.append((m.group(1), f, regel_van(t, m.start())))
uit = kop("MCP-tools (de koppeling met Claude)", "Patroon: `registerTool('naam'` in een `.mjs`-bestand dat geen toets is.")
uit += f"Aantal tools: **{len(tools)}**.\n\n| Tool | Waar |\n|---|---|\n"
for n, f, r in sorted(tools, key=lambda x: (x[1], x[2])):
    uit += f"| `{n}` | `{f}:{r}` |\n"
schrijf("mcp-tools.md", uit)

# ---------------------------------------------------------------- extern
host = defaultdict(set)
for f in SERVERCODE:
    if f.startswith("scripts/"):
        continue
    for h in re.findall(r"https://([a-zA-Z0-9.-]+\.[a-z]{2,})", lees(f)):
        host[h.lower()].add(f)
uit = kop(
    "Externe adressen",
    "Patroon: `https://<host>` in een `.mjs`-bestand dat geen toets is en niet in `scripts/` staat. Een adres in de code "
    "is nog geen koppeling: het kan ook een link in een tekst of een toegestane bron in de CSP zijn. Per koppeling "
    "uitzoeken wat er heen en terug gaat hoort bij de doorsnede over koppelingen.",
)
uit += f"Aantal hosts: **{len(host)}**.\n\n| Host | Modules | Bestanden |\n|---|---|---|\n"
for h in sorted(host, key=lambda h: (-len(host[h]), h)):
    uit += f"| `{h}` | {', '.join(sorted({module(f) for f in host[h]}))} | {', '.join('`' + f + '`' for f in sorted(host[h]))} |\n"
schrijf("extern.md", uit)

# ---------------------------------------------------------------- toetsen
scripts = json.loads(lees("package.json")).get("scripts", {})
keten = scripts.get("toets:keten", "") + " " + scripts.get("toets:bouw", "")
toetsen = [f for f in CODE if "toets" in os.path.basename(f)]
in_keten = {f for f in CODE if re.search(r"node " + re.escape(f) + r"(\s|$)", keten)}
uit = kop(
    "Toetsen",
    "Toetsbestand: een `.mjs`- of `.js`-bestand met `toets` in de naam. In de keten: het bestand staat als `node <bestand>` "
    "in `toets:bouw` of `toets:keten` in `package.json`. Een module kan zijn toets ook in het eigen bestand hebben "
    "(`node x.mjs --toets`); die staan onderaan.",
)
uit += f"Toetsbestanden: **{len(toetsen)}**. Stappen in de keten: {len(in_keten)}.\n\n| Module | Toetsbestand | In de keten |\n|---|---|---|\n"
for f in sorted(toetsen, key=lambda f: (module(f), f)):
    uit += f"| {module(f)} | `{f}` | {'ja' if f in in_keten else 'nee'} |\n"
uit += "\n## Stappen in de keten zonder `toets` in de naam\n\n"
uit += "".join(f"- `{f}`\n" for f in sorted(in_keten - set(toetsen))) or "Geen.\n"
schrijf("toetsen.md", uit)

# ---------------------------------------------------------------- modules
regels = defaultdict(int)
aantal = defaultdict(int)
soorten = defaultdict(lambda: defaultdict(int))
for f in BESTANDEN:
    mod = module(f)
    aantal[mod] += 1
    ext = os.path.splitext(f)[1].lstrip(".") or "(geen)"
    soorten[mod][ext] += 1
    if f.endswith((".mjs", ".js", ".html", ".css", ".py")):
        regels[mod] += lees(f).count("\n")
routes_mod = defaultdict(int)
for s, f, r in route_def:
    routes_mod[module(f)] += 1
taken_mod = defaultdict(set)
for n, f, r, i in taken:
    taken_mod[module(f)].add(n)
html_mod = defaultdict(int)
for f in html:
    html_mod[module(f)] += 1
toets_mod = defaultdict(int)
for f in toetsen:
    toets_mod[module(f)] += 1
vlag_mod = defaultdict(set)
for s, fs in vlag_code.items():
    for f in fs:
        vlag_mod[module(f)].add(s)

uit = kop(
    "Modules",
    "Een module is hier een map op het hoogste niveau van de repo. De losse bestanden in de hoofdmap staan apart onderaan, "
    "per bestand. De kolommen komen uit de andere lijsten in deze map. Regels: `.mjs`, `.js`, `.html`, `.css` en `.py` samen.",
)
uit += f"Bestanden in git: **{len(BESTANDEN)}**. Mappen op het hoogste niveau: **{len(aantal) - 1}**. Losse bestanden in de hoofdmap: {aantal['(root)']}.\n\n"
uit += "| Map | Bestanden | Regels code | Routes | Pagina's | Tabellen (gebruik) | Taken | Flags | Toetsbestanden |\n|---|---|---|---|---|---|---|---|---|\n"
for mod in sorted(m for m in aantal if m != "(root)"):
    uit += (
        f"| `{mod}/` | {aantal[mod]} | {regels[mod]} | {routes_mod[mod] or ''} | {html_mod[mod] or ''} | "
        f"{len(tabel_per_module[mod]) or ''} | {len(taken_mod[mod]) or ''} | {len(vlag_mod[mod]) or ''} | {toets_mod[mod] or ''} |\n"
    )
uit += "\n## Losse bestanden in de hoofdmap\n\n| Bestand | Regels | Routes | Tabellen (gebruik) | Taken gestart |\n|---|---|---|---|---|\n"
rroutes = defaultdict(int)
for s, f, r in route_def:
    rroutes[f] += 1
rtab = defaultdict(set)
for n, fs in gebruik.items():
    for f in fs:
        rtab[f].add(n)
rtaak = defaultdict(set)
for n, f, r, i in taken:
    rtaak[f].add(n)
for f in sorted(x for x in BESTANDEN if "/" not in x):
    r = lees(f).count("\n") if f.endswith((".mjs", ".js", ".html", ".css", ".py", ".json", ".md")) else ""
    uit += f"| `{f}` | {r} | {rroutes[f] or ''} | {len(rtab[f]) or ''} | {len(rtaak[f]) or ''} |\n"
schrijf("modules.md", uit)

rijen = [
    ("[modules.md](modules.md)", "mappen en losse bestanden, met regels, routes, tabellen, taken, flags en toetsen per map", f"{len(aantal) - 1} mappen, {aantal['(root)']} losse bestanden, {len(BESTANDEN)} bestanden"),
    ("[routes/](routes/routes.md)", "elke route met bestand en regel, een bestand per map", f"{len(route_def)}"),
    ("[tabellen/](tabellen/tabellen.md)", "elke tabel, de migratie die hem maakt en wie hem gebruikt", f"{len(tabel)}"),
    ("[achtergrondtaken.md](achtergrondtaken.md)", "elke taak met soort (regel of AI), interval en plek", f"{len(taken)} aanroepen, {len(namen)} namen"),
    ("[vlaggen.md](vlaggen.md)", "feature flags uit de migraties en de code", f"{len(alle)}"),
    ("[rechten.md](rechten.md)", "permissies per rol uit de migraties", f"{len(recht)}"),
    ("[schermen.md](schermen.md)", "pagina's, paden, service workers", f"{len(html)} pagina's, {len(statisch)} paden"),
    ("[mcp-tools.md](mcp-tools.md)", "de tools van de koppeling met Claude", f"{len(tools)}"),
    ("[extern.md](extern.md)", "externe adressen in de code", f"{len(host)} hosts"),
    ("[toetsen.md](toetsen.md)", "toetsbestanden en of ze in de keten staan", f"{len(toetsen)}"),
]
uit = kop("Inventaris van v1", "Elke lijst noemt bovenaan zijn eigen patroon en wat hij daardoor kan missen.")
uit += "| Lijst | Wat | Aantal op het meetpunt |\n|---|---|---|\n" + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in rijen)
uit += "\nOpnieuw maken en de werkwijze: [../aanpak/aanpak.md](../aanpak/aanpak.md).\n"
schrijf("inventaris.md", uit)

print(f"commit {HEAD[:8]} ({BRANCH}, {DATUM})")
print(f"bestanden {len(BESTANDEN)}, modules {len(aantal) - 1}, routes {len(route_def)}, tabellen {len(tabel)}, "
      f"taken {len(taken)}, flags {len(alle)}, permissies {len(recht)}, pagina's {len(html)}, paden {len(statisch)}, "
      f"mcp-tools {len(tools)}, hosts {len(host)}, toetsbestanden {len(toetsen)}")
