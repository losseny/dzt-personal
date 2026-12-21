# VSL-07 De verslagronde: wachten, herkansen, fout

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke minuut zoekt de ronde Wispr-meetings die klaar zijn voor een verslag en maakt in twee delen wat nog ontbreekt: eerst verslag en taken (VSL-04, VSL-05), dan het recap-voorstel (VSL-06). Een fout wacht oplopend langer; na een vast aantal pogingen staat de meeting op `fout`.
- **Stand in v1:** flag `verslag`, beginwaarde true (`migraties/1056-verslag.sql:25-27`); met de vlag uit geeft de ronde `uit` (`verslag/verslag.mjs:234`). `[gecontroleerd]`.
- **Wie:** het systeem, als de eigenaar; zonder gebruiker met het e-mailadres `EIGENAAR` doet de taak niets (`server.mjs:2338-2339`).
- **Schermen:** geen scherm. De stand (`verslag`, `verslag_fout`, `verslag_pogingen`) wordt buiten `verslag/` door geen gelezen bestand getoond (zoekopdracht op `verslag_fout` en `verslag_pogingen`).
- **Routes, functie of taak:** achtergrondtaak `verslag`, elke `60e3` ms, soort regel (`server.mjs:2337`, `achtergrond.mjs:46`); `verslagRonde` (`verslag/verslag.mjs:233-251`), `maakVerslag` (`verslag/verslag.mjs:211-227`).
- **Regels:**
  - Klaar voor een verslag: `wispr_meeting.verslag = 'wacht'`, de wachttijd voorbij, de notitie niet privé en niet verwijderd, door de eigenaar gemaakt, door het dossier gelezen in de huidige versie (`ai_rv = row_version` en `dossier_uitkomst` gezet) en met een klant (van het project, anders van de notitie) (`verslag/verslag.mjs:235-239`).
  - Hooguit twee meetings per ronde (`max = 2`), de oudste eerst (`verslag/verslag.mjs:233`, `verslag/verslag.mjs:239`).
  - Deel 1 wordt overgeslagen als `taken` al gezet is; deel 2 doet niets als het voorstel er al is (`verslag/verslag.mjs:222`, `verslag/verslag.mjs:191`).
  - Een storing van de agenda is een fout met code `agenda`, behalve bij de laatste poging: dan gaat het verslag zonder deelnemers (`verslag/verslag.mjs:214-219`).
  - Een fout: `verslag_pogingen` plus één, de code (hooguit 100 tekens) in `verslag_fout`, de volgende poging na `5 * 2^pogingen` minuten; vanaf `POGINGEN` (6) stand `fout` (`verslag/verslag.mjs:30`, `verslag/verslag.mjs:243-247`).
  - Klaar: stand `klaar`, `verslag_op`, fout en wachttijd leeg (`verslag/verslag.mjs:224-225`).
  - De taak logt alleen tellingen als er iets klaar of fout is; uitkomst `uit`, `mislukt` of `ok` (`server.mjs:2341-2342`).
- **Gegevens:** leest `wispr_meeting`, `notitie`, `project`, `klant`, `feature_flag`; schrijft `wispr_meeting`.
- **Toets:** `verslag/toets.mjs:111` (wacht op het dossier), `verslag/toets.mjs:119` (een fout wacht oplopend), `verslag/toets.mjs:176` (na `POGINGEN` stand fout).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verslagRonde`, `POGINGEN` | `verslag/verslag.mjs:233`, `verslag/verslag.mjs:30` |
| `maakVerslag` | `verslag/verslag.mjs:211` |
| Taak `verslag` | `server.mjs:2335-2343` |
