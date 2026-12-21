# ACH-31 Stille uren en rust

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee controles die een ronde voor het versturen van een melding kan doen: de stille uren (buiten 08:00 tot 20:00 Nederlandse tijd) en de rust van de eigenaar (uit de module voor aanwezigheid).
- **Stand in v1:** de stille uren zijn aan; de rust werkt alleen als de aanwezigheid in die andere module aan staat (`locatie/routes.mjs:64-70`).
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `stilUur(ms)` (`push.mjs:101`), `werkStil(db, ms)` (`push.mjs:107`), de grenzen `STIL_VOOR` en `STIL_VANAF` (`push.mjs:16`). `stilUur` wordt gebruikt in `push.mjs:119`, `server.mjs:2104` en geimporteerd in `groei/rapport.mjs:14`, `teambord/routes.mjs:21`, `werk/projecten.mjs:25`, `werk/push.mjs:13`, `werk/escalatie.mjs:23`. `werkStil` wordt gebruikt in `notitie-dossier.mjs:240`, `locatie/herinnering.mjs:40`, `locatie/herinnering.mjs:49`, `mail/stil.mjs:173`, `kantoor/dossier.mjs:50`, `kantoor/motor.mjs:1172`, `meldingen/bundel.mjs:194`, `meldingen/bundel.mjs:221`, `meldingen/bundel.mjs:272`, `declaraties/bundel.mjs:129`.
- **Regels:**
  - Stil is het als het uur in `Europe/Amsterdam` kleiner is dan 8 of 20 of groter (`push.mjs:16`, `push.mjs:100-101`).
  - `werkStil` is waar in de stille uren of als `inRust` van de module voor aanwezigheid waar is (`push.mjs:107`, `push.mjs:13`).
  - `werkStil` geeft geen eigen code voor de rust terug: alleen waar of onwaar (`push.mjs:102-106`).
  - Het weekend of een feestdag speelt in deze twee functies geen rol (`push.mjs:100-107`).
- **Gegevens:** `werkStil` leest via `inRust` de tabellen van de module voor aanwezigheid.
- **Toets:** `locatie/toets.mjs:249-252`.
- **Zekerheid:** `[gecontroleerd]` voor `push.mjs`; `inRust` is alleen op `locatie/routes.mjs:64-70` gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stilUur`, `werkStil`, `uurIn` | `push.mjs:101`, `push.mjs:107`, `push.mjs:100` |
| `inRust` | `locatie/routes.mjs:65` |
