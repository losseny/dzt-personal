# Werknemers en locatie: toetsen

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `werknemers/toets.mjs` (179 regels) | ja (`package.json:18`); los met `npm run toets:werknemers` (`package.json:128`) | De kern: keuring, plan, stand, signalen (`werknemers/toets.mjs:13-44`); de volgende stap (`werknemers/toets.mjs:46-55`); `seinVan` (`werknemers/toets.mjs:57-78`); de hook als proces faalt stil (`werknemers/toets.mjs:80-86`); de database en het script, met de controle dat de runtime-rol geen sleutel maakt (`werknemers/toets.mjs:88-112`); de route van het sein, met 404 zonder geldige sleutel, 400 bij een vraag, 404 voor een andere werkplek en geen audit (`werknemers/toets.mjs:125-147`); het bord alleen voor de eigenaar (`werknemers/toets.mjs:149-154`); het belletje achter de flag en één per wachtbeurt (`werknemers/toets.mjs:156-165`); opruimen na 30 dagen (`werknemers/toets.mjs:166-173`). Draait tegen een toetsdatabase, nooit productie (`werknemers/toets.mjs:96`) |
| `locatie/toets.mjs` (396 regels) | ja (`package.json:18`); los met `npm run toets:locatie` (`package.json:127`) | De kern: `huidig`, `na`, `rust` (met wintertijd), `chip`, `keurSeintje` en `sleutelHash` (`locatie/toets.mjs:15-69`); de broncode: geen privébron in `locatie/`, geen `locatie_` in `kantoor/`, de stille uren alleen in `push.mjs` (`locatie/toets.mjs:70-80`); het script (`locatie/toets.mjs:113`); de route van het seintje met rem (`locatie/toets.mjs:133-200`); `GET /api/aanwezig` (`locatie/toets.mjs:201-226`); het script van Vandaag geserveerd en aangesloten (`locatie/toets.mjs:227-233`); opruimen (`locatie/toets.mjs:234-248`); rust in de werkpushes (`locatie/toets.mjs:249-288`); de herinnering bij aankomst (`locatie/toets.mjs:289-370`); de back-up zonder de stand (`locatie/toets.mjs:371`) |

In `bouwpoort.json` staan voor `locatie/toets.mjs` 44 en voor `werknemers/toets.mjs` 1 vaste datums als nulmeting (`bouwpoort.json:53`, `bouwpoort.json:115`, `bouwpoort.mjs:6`).

Van de toetsbestanden zijn de koppen van de blokken gelezen, niet elke bewering.

## Wat de toetsen niet dekken, voor zover te zien

- Het scherm Werknemers in `portaal/portaal.js`: geen toets gevonden.
- Het lezen van het serverlog voor de achtergrondcollega's: alleen dat het veld een lijst is (`werknemers/toets.mjs:154`).
- De rem van 600 seinen per uur: in `werknemers/toets.mjs` geen controle op 429 gevonden; voor het seintje wel (`locatie/toets.mjs:187`).
- Het gedrag van de chip en de avondstand in de browser; volgens de toets "in de browser getoetst", buiten de repo (`locatie/toets.mjs:227`).
- `huidigeStand` voor andere modules, behalve via de herinnering.
- De hook met echte gebeurtenissen van Claude Code; de toets gebruikt nagebootste gebeurtenissen (`werknemers/toets.mjs:57-78`).
