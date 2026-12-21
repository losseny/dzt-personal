# PDO-20 De storingsgeschiedenis van een apparaat

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per apparaat de meldingen uit de monitoring: tellingen, een balk van de laatste 30 dagen, de meldingen per 100 en de tickets uit storingen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:466-490`). `[gecontroleerd]`.
- **Wie:** alleen `werk.gebruiken`, met de vlag `werk` aan en niet het agent-account; een partner niet (`werk/projectdoc.mjs:467`, `werk/scherm.js:3031`).
- **Schermen:** Werk, apparaatprofiel: de kleur in de kop, het blok Storingsgeschiedenis met Vorm, Tickets en Meldingen met Meer meldingen; daarnaast het paneel Betrouwbaarheid (`werk/scherm.js:3056-3080`, `werk/scherm.js:3089`, `werk/scherm.js:3121-3122`).
- **Routes, functie of taak:** `GET /api/projectdocrij/:id/storingen` en `?voor=<tijdstip>` (`werk/projectdoc.mjs:466`).
- **Regels:** zonder apparaat in de monitoring dat aan deze regel hangt `gekoppeld: false` (`werk/projectdoc.mjs:469-471`). De dagen zijn de 30 kalenderdagen in Europe/Amsterdam (`werk/projectdoc.mjs:476-479`). Meldingen per 100; met `voor` de 100 daarvoor (`werk/projectdoc.mjs:480-485`). De tickets zijn tot 20 werkitems met bron `storing` waarvan het eerste deel van `bron_ref` een van de apparaat-id's is (`werk/projectdoc.mjs:486-487`). "Nu gemeld" is een melding in de laatste 24 uur (`werk/projectdoc.mjs:488`).
- **Gegevens:** leest `apparaat`, `apparaat_melding`, `werkitem`, `projectdoc`.
- **Toets:** `werk/toets-projectdoc.mjs:343`, `werk/toets-projectdoc.mjs:668`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectdocrij/:id/storingen'`, `docProfiel` | `werk/projectdoc.mjs:466`, `werk/scherm.js:3028` |
