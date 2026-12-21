# WNL-16 Rust en het dempen van werkpushes

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** is de eigenaar thuis na werktijd, in het weekend of op een feestdag, dan geldt rust: pushes over werk aan hem blijven dan uit.
- **Stand in v1:** alleen met `aanwezig` = `aan` (`locatie/routes.mjs:64-68`); beginwaarde `uit` (`migraties/701-locatie-aanwezig.sql:5`). In `schaduw` geldt geen rust; de chip toont dan alleen "· rust" erbij ([WNL-17](wnl-17-de-chip-op-vandaag.md)).
- **Wie:** alleen de eigenaar (`push.mjs:113-114`).
- **Schermen:** geen; zie de avondstand ([WNL-18](wnl-18-de-avondstand-op-vandaag.md)) voor wat het scherm doet.
- **Routes, functie of taak:** `rust` (`locatie/kern.mjs:43-46`), `inRust` (`locatie/routes.mjs:65-70`). Gebruikt door `werkStil` (`push.mjs:107`) en `pushRonde` (`push.mjs:117-120`).
- **Regels:**
  - Rust = de stand is `thuis` en het is geen werkdag (zaterdag, zondag of een feestdag) of het is op een werkdag 17:30 of later in Amsterdam (`locatie/kern.mjs:43-46`, `WERKDAG` in `mail/planblok.mjs:33`, `feestdag` in `mail/planblok.mjs:70`). Vóór 09:00 op een werkdag is het geen rust (`locatie/kern.mjs:45`).
  - `inRust` geeft bij elke fout nee (`locatie/routes.mjs:64`, `locatie/routes.mjs:69`).
  - `werkStil` = de stille uren (vóór 08:00 of vanaf 20:00, `push.mjs:16`, `push.mjs:101`) of rust (`push.mjs:107`). Gebruikt vóór pushes die alleen naar de eigenaar gaan: `notitie-dossier.mjs:240`, `mail/stil.mjs:173`, `kantoor/dossier.mjs:50`, `meldingen/bundel.mjs:194`, `kantoor/motor.mjs:1172`, `declaraties/bundel.mjs:129` en de herinnering `locatie/herinnering.mjs:40`.
  - `pushRonde` slaat in de rust alleen de eigenaar als ontvanger over; collega's krijgen hun vraag (`push.mjs:113-120`).
  - Geen eigen statuscode voor rust: een ronde in de rust geeft `stil`, omdat een code `rust` in het log zou zeggen dat de eigenaar thuis is (`push.mjs:103-104`).
- **Gegevens:** leest `locatie_beleid`, `locatie_aanwezig`.
- **Toets:** `locatie/toets.mjs:41-53` (rust), `locatie/toets.mjs:249-288` (werkpushes), `locatie/toets.mjs:76-80` (de stille uren alleen in `push.mjs`).
- **Zekerheid:** `[gecontroleerd]` voor `rust`, `inRust` en `werkStil`; de aanroepers buiten deze module zijn alleen op de regel van de aanroep gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rust`, `werkdag` | `locatie/kern.mjs:46`, `locatie/kern.mjs:43` |
| `inRust` | `locatie/routes.mjs:65` |
| `werkStil`, `pushRonde` | `push.mjs:107`, `push.mjs:117` |
