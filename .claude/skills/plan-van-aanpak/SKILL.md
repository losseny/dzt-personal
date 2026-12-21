---
name: plan-van-aanpak
description: Maak samen met Losseny een plan van aanpak en roadmap voor een nieuwe versie van een systeem, op basis van de ontleding van de oude versie. Gebruik dit bij "tijd voor een plan van aanpak", "maak een roadmap voor <project>", "hoe gaan we v2 van <project> aanpakken", "werk de milestones en features uit", of na het ontleden met de skill code-ontleden. Loopt in tien stappen van doel en eisen via de overgang, de afbakening per module en de techniek naar milestones en features, met risico's en open punten. Elk onderdeel is een voorstel tot Losseny het besluit; zijn woorden staan letterlijk in de documenten. Met een bestand per stap, het sjabloon voor een feature, de opdracht en het werkscript voor de schrijvers en twee scripts. Gebaseerd op het plan van aanpak voor DZT-portaal v2 van 21 december 2026; bedoeld om ook voor Neryx te gebruiken.
---

# Plan van aanpak

Volg altijd `CLAUDE.md`. Het uitgewerkte voorbeeld staat in `development/dzt-portal-v2/roadmap/` (begin bij `roadmap.md`).

**Waarom deze skill bestaat:** besluit Losseny, 21 december 2026: *"de manier hoe we de pva/roadmap maken wordt een skill zodat we
hetzelfde kunne doen voor neryx"*.

**Wat er eerst moet zijn:** de ontleding van de oude versie, gemaakt met de skill `code-ontleden` (de map `v1/` naast `roadmap/`).

## Wat het oplevert

In `development/<project>-v2/roadmap/`:

| Bestand of map | Wat |
|---|---|
| `roadmap.md` | Het begin: de stand, het plan met de stand per stap, wat er in de map staat en het logboek |
| `doel.md`, `eisen.md` | Waarom, wat en voor wie; een korte lijst eisen |
| een bestand per wens | Wat de nieuwe versie meer moet kunnen |
| `knelpunten-v1/` | De knelpunten van de oude versie, geteld en in thema's |
| `uitgangspunten.md` | Wie beslist, wie bouwt, waar het draait, hoe we plannen |
| `overgang.md` | Hoe de nieuwe versie de oude vervangt |
| `afbakening/` | Per module of hij meegaat en hoe |
| `techniekkeuze.md`, `opbouw/` | De techniek en de opbouw, als basis voor de code templates |
| `milestones/` | De milestones, per milestone de features, de controle en de twijfelgevallen |
| `risicos.md`, `open-punten.md` | Wat er mis kan gaan en alles wat nog open is |
| `scripts/` | `milestones.py` |

## De stappen

Zeg bij elke stap eerst waar je in het plan bent, wat je doet en wat je ermee bereikt. Lees het bestand van de stap voor je begint.

| Stap | Wat we beslissen | Klaar als | Bestand |
|---|---|---|---|
| 1. Voorbereiden | Wat is er nieuw; is de volgorde van de stappen goed | Losseny heeft de werkwijze goedgekeurd | [01-voorbereiden.md](stappen/01-voorbereiden.md) |
| 2. Doel en eisen | Waarom, wat en voor wie; de eisen | De lijst eisen is goedgekeurd | [02-doel-en-eisen.md](stappen/02-doel-en-eisen.md) |
| 3. Knelpunten | Niets: een overzicht als onderbouwing | De telling en de thema's staan er | [03-knelpunten.md](stappen/03-knelpunten.md) |
| 4. Uitgangspunten | Wie beslist, wie bouwt, waar het draait, hoe we plannen | De besluiten staan er met zijn woorden | [04-uitgangspunten.md](stappen/04-uitgangspunten.md) |
| 5. Overgang | In één keer of per module; bijhouden wat de oude versie verandert | De manier is gekozen | [05-overgang.md](stappen/05-overgang.md) |
| 6. Afbakening | Per module: gaat hij mee, waar en is hij een kernmodule | Elk domein is besloten | [06-afbakening.md](stappen/06-afbakening.md) |
| 7. Techniek en opbouw | De techniek, de lagen, de database, de regels voor de template | De techniek is besloten | [07-techniek-en-opbouw.md](stappen/07-techniek-en-opbouw.md) |
| 8. Milestones en features | De bakken, hun volgorde en de features | De controle klopt en de milestones zijn goedgekeurd | [08-milestones-en-features.md](stappen/08-milestones-en-features.md) |
| 9. Risico's en open punten | Wat kan misgaan en wie beslist erover | Beide bestanden staan er | [09-risicos-en-open-punten.md](stappen/09-risicos-en-open-punten.md) |
| 10. Afronden | Samenvoegen, het eindverslag | Alles staat in `main` op zijn woord | [10-afronden.md](stappen/10-afronden.md) |

Niet als losse stap: de ontwerpregels per thema van de knelpunten. Die komen bij het oppakken van het werk, per feature (besluit
Losseny, 21 december 2026). Alleen de paar regels die de opbouw bepalen gaan mee in stap 7.

## Wat er in deze map staat

| Bestand | Wat |
|---|---|
| [sjabloon-feature.md](sjabloon-feature.md) | De vorm van een feature, met een statusblok zoals bij Logidon |
| [opdracht-feature-schrijver.md](opdracht-feature-schrijver.md) | De opdracht voor een schrijver van features, leesbaar |
| [werkstroom-features.js](werkstroom-features.js) | Het werkscript dat de schrijvers per domein start |
| `scripts/milestones.py` | Stap 8: de indeling in milestones (in het script), de overzichten en de controle |
| `scripts/knelpunten.py` | Stap 3: de knelpunten bundelen per domein; hoort in de map `scripts/` van de ontleding |
| `scripts/project.json` | Het meetpunt dat de scripts lezen |

Kopieer `milestones.py` en `project.json` naar `roadmap/scripts/`, vul ze in en draai alles met `python3 -I`.

## Vaste regels

- **Stap voor stap, in gesprek.** Claude legt voor, Losseny besluit. Begin niet aan de roadmap voor hij dat zegt.
- **Een voorstel van Claude is geen besluit.** Zet de status pas op "besloten" na zijn woord, met de datum en het citaat. Bij "akkoord"
  of "voor de rest is het goed" geldt wat Claude voorstelde; schrijf dat erbij.
- **Niets weggooien.** Verandert een besluit of een voorstel, streep de oude tekst dan door en zet de nieuwe erachter.
- **Geen data, doorlooptijden, kansen of kosten van Claude.** Alleen wat bekend is; de rest is `[onbekend]` of "niet nagezocht".
- **Geen oplossingen bij een knelpunt.** Een knelpunt is een waarneming; een regel voor de template is geen oplossing voor één geval.
- **De eis "alles wat de oude versie kan" gaat voor.** Stel alleen voor iets weg te laten als er een besluit is dat het vervalt.
- **De repo van de oude versie is alleen lezen.** Ook een regel voor de werkregels van die repo is een voorstel in de roadmap.
- **Eén onderwerp per bestand** (`CLAUDE.md` §2), met een hoofdbestand per map.
- **Een advies uit algemene kennis heet zo.** Zeg wat niet is nagezocht.
- **Schrijvers (agents) alleen na het woord van Losseny,** met het model en het aantal tegelijk dat hij koos.
- **Git:** een worktree per stap; samenvoegen in `main` alleen op zijn woord; pushen doet hij zelf.

## Wat je altijd eerlijk zegt

- Wat een voorstel is en wat besloten is.
- Wat je zelf hebt gelezen en wat op het werk van een schrijver leunt.
- Wat op iets wacht en waarop.
- Wat er misging en wat het kostte.

## Wat anders kan zijn bij een ander project

- **Meer repo's en een andere techniek** (Neryx: Python met React, Electron en React Native): de techniekkeuze is daar een veel
  grotere vraag dan bij het portaal. Voorstel van Claude bij het portaal: die keuze pas maken na het ontleden.
- **Een systeem dat bij klanten draait:** de overgang weegt zwaarder.
- **Grenzen aan AI:** bij Neryx mag AI niet overal, vanwege de WBSO. Vraag in stap 4 waar wel en waar niet.
- **Een andere plek:** voor Neryx staat de analyse voor de roadmap en de WBSO in `~/Projects/roadmap` (`CLAUDE.md` §1). Vraag waar
  het plan van aanpak moet komen.
