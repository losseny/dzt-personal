#!/usr/bin/env python3
"""Trek per domein een steekproef van beweringen voor de tweede lezer.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/v1/scripts/steekproef.py

Een bewering is een zin uit een functionaliteitsbestand die zelf een vindplaats `bestand:regel` heeft, uit de regels Wat, Stand in v1,
Wie, Schermen, Routes, Regels en Gegevens. Niet getrokken: de regel Toets (de toetsen zijn alleen op de koppen gelezen), de tabel
"Ingangen voor het vervolgonderzoek" (fase 2 vervallen) en de beschrijvingen die bij de verplaatsingen van 21 december 2026 nog
veranderen (zie UITSLUITEN).

De trekking is vast (startwaarde ZAAD): wie het script opnieuw draait op dezelfde documentatie krijgt dezelfde beweringen. Schrijft per
domein controle/tweede-lezer/<domein>.md met een lege kolom voor het oordeel. Bestaat het bestand al, dan wordt het niet overschreven.
"""
import os
import random
import re

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZAAD = 20261221
PER_DOMEIN = 13
SOORTEN = ("Wat", "Stand in v1", "Wie", "Schermen", "Routes, functie of taak", "Regels", "Gegevens")
VIND = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:mjs|js|sql|html|css|py|json|md|sh|yml|webmanifest|ps1)):(\d+)(?:-(\d+))?`")
REGEL = re.compile(r"^- \*\*(.+?):\*\* (.+)$")
# Bestanden die bij de verplaatsingen van 21 december 2026 nog veranderen: niet trekken.
UITSLUITEN = ("jedag.js", "kantoor/vraag.mjs", "dzt-voor-het-team.md", "dashboardkeuze.mjs", "offertewijziging.mjs", "voorstel-toets.mjs",
              "mail/cc-dagzin.js", "werk/overleg.mjs", "manifest.json", "uit-38-")


def zinnen(tekst):
    """Knip een regel in zinnen; een zin eindigt na een vindplaats tussen haakjes, gevolgd door ; of ."""
    return [z.strip() for z in re.split(r"(?<=`\))[;.]\s+|(?<=`\)\.)\s+", tekst) if VIND.search(z)]


def main():
    mod = os.path.join(BASIS, "modules")
    uit = os.path.join(BASIS, "controle", "tweede-lezer")
    os.makedirs(uit, exist_ok=True)
    for dom in sorted(d for d in os.listdir(mod) if os.path.isdir(os.path.join(mod, d))):
        pool = []
        for r, ds, fs in os.walk(os.path.join(mod, dom)):
            if os.sep + "functionaliteiten" not in r:
                continue
            for f in sorted(fs):
                pad = os.path.join(r, f)
                if not f.endswith(".md"):
                    continue
                tekst = open(pad, encoding="utf-8").read()
                if any(u in tekst or u in f for u in UITSLUITEN):
                    continue
                kop = tekst.splitlines()[0].lstrip("# ").strip()
                for regel in tekst.split("## Ingangen")[0].splitlines():
                    m = REGEL.match(regel)
                    if m and m.group(1) in SOORTEN:
                        for z in zinnen(m.group(2)):
                            pool.append((os.path.relpath(pad, BASIS), kop, m.group(1), z))
        pool.sort()
        keus = random.Random(f"{ZAAD}-{dom}").sample(pool, min(PER_DOMEIN, len(pool)))
        doel = os.path.join(uit, dom + ".md")
        if os.path.exists(doel):
            print(f"{dom}: {len(pool)} beweringen; {doel} bestaat al, niet overschreven")
            continue
        t = f"# Tweede lezer: {dom}\n\n"
        t += "**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).\n\n"
        t += f"**Steekproef:** {len(keus)} van de {len(pool)} beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde {ZAAD}).\n\n"
        t += "**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.\n\n"
        t += "| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |\n|---|---|---|---|---|---|\n"
        for i, (pad, kop, soort, z) in enumerate(keus, 1):
            link = os.path.relpath(os.path.join(BASIS, pad), uit)
            t += f"| {i} | [{kop}]({link}) | {soort} | {z.replace('|', '¦')} | | |\n"
        with open(doel, "w", encoding="utf-8") as h:
            h.write(t)
        print(f"{dom}: {len(keus)} van {len(pool)}")


main()
