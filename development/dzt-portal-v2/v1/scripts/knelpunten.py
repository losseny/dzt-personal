#!/usr/bin/env python3
"""Bundel de knelpunten van alle modules van v1 tot een overzicht per domein, als bron voor de roadmap van v2.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/v1/scripts/knelpunten.py

Leest modules/<domein>/<module>/knelpunten.md. Een knelpunt is een genummerde regel in de vorm `N. **Titel.** tekst`. Schrijft
../roadmap/knelpunten-v1/knelpunten-v1.md (de telling) en per domein ../roadmap/knelpunten-v1/<domein>.md (per module de titels met
een link). De tekst en de vindplaatsen blijven in het bestand van de module; dit overzicht neemt alleen de titel over.
Een knelpunt dat alleen nog verwijst naar een andere module (na een verplaatsing) wordt overgeslagen.
"""
import os
import re

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(BASIS, "modules")
UIT = os.path.join(os.path.dirname(BASIS), "roadmap", "knelpunten-v1")
PUNT = re.compile(r"^(\d+)\. \*\*(.+?)\*\*\s*(.*)$")
MEET = "**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `v1/scripts/knelpunten.py`."


def titel(pad):
    with open(pad, encoding="utf-8") as h:
        return h.readline().lstrip("# ").strip()


def verwijzing(rest):
    return rest.lower().startswith(("verplaatst", "zie ")) or "staat nu als knelpunt" in rest.lower()


os.makedirs(UIT, exist_ok=True)
telling = []
for dom in sorted(d for d in os.listdir(MOD) if os.path.isdir(os.path.join(MOD, d))):
    dtitel = titel(os.path.join(MOD, dom, dom + ".md"))
    t = f"# Knelpunten van v1: {dtitel}\n\n{MEET}\n\n**Hoort bij:** [knelpunten-v1.md](knelpunten-v1.md).\n\n"
    t += "Waarnemingen uit de ontleding van v1, zonder oplossing. Per knelpunt alleen de titel; de beschrijving met vindplaatsen staat in het bestand van de module.\n"
    totaal = 0
    for mod in sorted(m for m in os.listdir(os.path.join(MOD, dom)) if os.path.isdir(os.path.join(MOD, dom, m))):
        pad = os.path.join(MOD, dom, mod, "knelpunten.md")
        if not os.path.exists(pad):
            continue
        punten = []
        for regel in open(pad, encoding="utf-8"):
            m = PUNT.match(regel.strip())
            if m and not verwijzing(m.group(3)) and not verwijzing(m.group(2)):
                punten.append((int(m.group(1)), m.group(2).rstrip(".")))
        link = os.path.relpath(pad, UIT)
        t += f"\n## {mod} ({len(punten)})\n\nBron: [{mod}/knelpunten.md]({link}).\n\n"
        t += "".join(f"- {n}. {s}\n" for n, s in punten)
        telling.append((dtitel, dom, mod, len(punten)))
        totaal += len(punten)
    with open(os.path.join(UIT, dom + ".md"), "w", encoding="utf-8") as h:
        h.write(t)

som = sum(n for *_, n in telling)
t = f"# Knelpunten van v1: overzicht\n\n{MEET}\n\n**Hoort bij:** [../roadmap.md](../roadmap.md).\n\n"
t += "**Waarom dit bestand bestaat:** Losseny vroeg op 21 december 2026 wat er in v1 het slechtst werkt (*\"niet specifiek iets kan je dat niet uot de analyse halen??\"*). Dit is de telling van alle knelpunten uit de ontleding; de indeling in thema's staat in [themas.md](themas.md).\n\n"
t += f"Totaal: **{som}** knelpunten in {len(telling)} modules.\n\n| Domein | Module | Knelpunten | Lijst |\n|---|---|---|---|\n"
for dtitel, dom, mod, n in telling:
    t += f"| {dtitel} | {mod} | {n} | [{dom}.md]({dom}.md) |\n"
with open(os.path.join(UIT, "knelpunten-v1.md"), "w", encoding="utf-8") as h:
    h.write(t)
print(som, "knelpunten in", len(telling), "modules")
