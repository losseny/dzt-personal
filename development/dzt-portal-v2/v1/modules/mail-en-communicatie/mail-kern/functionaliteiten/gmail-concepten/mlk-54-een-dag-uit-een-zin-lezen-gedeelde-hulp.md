# MLK-54 Datumhulp uit het Command Center (gedeelde hulp)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (deel), 21 december 2026:** het bestand `mail/cc-dagzin.js` hoort sinds het besluit van Losseny van 21 december 2026 bij de module mail-weging-en-concepten; de beschrijving staat nu in [MLW-46](../../../mail-weging-en-concepten/functionaliteiten/acties/mlw-46-de-dag-uit-een-zin-lezen.md). Het deel over `mail/cc-dagzin.js` is hier weggehaald (besluit Losseny, 21 december 2026: *"alles klopt"*). Wat overblijft, is `mail/cc-datum.js`; dat bestand blijft bij mail-kern. De oude titel was "Een dag uit een zin lezen (gedeelde hulp)".

- **Wat:** een gekopieerd bestand uit het Command Center met datumhulp: de kalenderdag in Amsterdamse tijd, een ISO-datum of -datetime terugknippen naar de kalenderdag, hele dagen tussen twee datums, de volgende dag, de eerstvolgende maandag, een sorteersleutel op deadline of checkdatum en het moment van een tijdstempel met een zone (`mail/cc-datum.js:10-95`).
- **Stand in v1:** aan als bibliotheek. `mail/cc-datum.js` wordt gebruikt door `mail/werklijst.mjs` (`volgendeMaandag`, `mail/werklijst.mjs:17`), `mail/acties.mjs` (`volgendeMaandag` en `dagenTussen`, `mail/acties.mjs:15`) en `mail/cc-dagzin.js` (`dagenTussen` en `vandaagInAmsterdam`, `mail/cc-dagzin.js:3`). De laatste twee horen bij mail-weging-en-concepten. Geen ander bestand in de repo noemt `cc-datum`. `[gecontroleerd]` (zoekopdracht op 21 december 2026).
- **Wie:** geen gebruiker.
- **Schermen:** geen.
- **Routes, functie of taak:** `vandaagInAmsterdam` (`mail/cc-datum.js:11`), `alsDatum` (`mail/cc-datum.js:21`), `dagenTussen` (`mail/cc-datum.js:28`), `volgendeDag` (`mail/cc-datum.js:42`), `volgendeMaandag` (`mail/cc-datum.js:53`), `datumSleutel` (`mail/cc-datum.js:65`), `momentVan` (`mail/cc-datum.js:89`).
- **Regels:** niet hier wijzigen; fixes horen in het Command Center en worden opnieuw gekopieerd (`mail/cc-datum.js:1-2`). Het bestand leest zelf geen klok: de dag of het moment wordt meegegeven (commentaar `mail/cc-datum.js:4-5`; geen `Date.now` of `new Date()` zonder argument in het bestand). `dagenTussen`, `volgendeDag` en `volgendeMaandag` geven een fout bij een ongeldige datum (`mail/cc-datum.js:31-32`, `mail/cc-datum.js:44-45`, `mail/cc-datum.js:55-56`). Is de dag zelf een maandag, dan geeft `volgendeMaandag` die van de week erna (`mail/cc-datum.js:48-58`). Een tijdstempel zonder zone geeft bij `momentVan` `null` (`mail/cc-datum.js:85-92`). In de werklijst geeft `volgendeMaandag` de deadline van een teamtodo (`mail/werklijst.mjs:588`).
- **Gegevens:** geen.
- **Toets:** geen eigen toets in de repo gevonden (geen toetsbestand noemt `cc-datum`, gezocht op 21 december 2026).
- **Zekerheid:** `[gecontroleerd]`; `mail/cc-datum.js` is helemaal gelezen (95 regels).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgendeMaandag`, `dagenTussen`, `vandaagInAmsterdam` | `mail/cc-datum.js:53`, `mail/cc-datum.js:28`, `mail/cc-datum.js:11` |
| `alsDatum`, `volgendeDag`, `datumSleutel`, `momentVan` | `mail/cc-datum.js:21`, `mail/cc-datum.js:42`, `mail/cc-datum.js:65`, `mail/cc-datum.js:89` |
| Gebruik in de werklijst | `mail/werklijst.mjs:17`, `mail/werklijst.mjs:588` |
