# KTH-04 Verzending van een prijsaanvraag herkennen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem ziet dat een prijsaanvraag uit het dossier echt is verstuurd en zet de inkoopvraag van concept op wacht, met de datum om op te volgen.
- **Stand in v1:** aan zolang de motor van het Kantoor loopt: de ronde hangt in `meldRonde` (`kantoor/motor.mjs:1152`), die de lus van het Kantoor hooguit eens per minuut start (`kantoor/motor.mjs:1199-1201`) en alleen met de flag `kantoor.motor` (`kantoor/motor.mjs:1192`). Deze stap hangt niet af van werkdag of tijd. `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde draait als de eigenaar (`kantoor/dossier.mjs:43-46`).
- **Schermen:** geen scherm; het resultaat staat op de kaart van KTH-01.
- **Routes, functie of taak:** `dossierRonde`, stap 1 (`kantoor/dossier.mjs:52-63`); taak `kantoor` (`kantoor/motor.mjs:1207`).
- **Regels:** alleen inkoopvragen met `stand = 'concept'` (`kantoor/dossier.mjs:58`). Gezocht wordt het eerste uitgaande, niet gewiste bericht met `[<offertenummer>]` in het onderwerp (hoofdletters tellen niet) aan of in cc het adres van de leverancier (`kantoor/dossier.mjs:54-57`). Het thread-id van Gmail moet uit 10 tot 24 hex-tekens bestaan, anders wordt de rij overgeslagen (`kantoor/dossier.mjs:59`). De rij krijgt `stand = 'wacht'`, `gmail_thread`, `verstuurd_op` en `opvolgen_op` = twee werkdagen na de verzending (`kantoor/dossier.mjs:60-61`, `OPVOLGEN_NA`, `kantoor/dossier.mjs:33`). Werkdagen zijn maandag tot en met vrijdag in Europe/Amsterdam, zonder feestdagen (`kantoor/dossier.mjs:24-32`).
- **Gegevens:** leest `offerte`, `mail_messages`, `mail_threads`; schrijft `offerte_inkoop`.
- **Toets:** `kantoor/toets-dossier.mjs:77-89`; werkdagen `kantoor/toets-dossier.mjs:8-20`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde` stap 1 | `kantoor/dossier.mjs:52` |
| `dagVan`, `isWerkdag`, `plusWerkdagen` | `kantoor/dossier.mjs:25`, `kantoor/dossier.mjs:26`, `kantoor/dossier.mjs:28` |
| Aanroep in `meldRonde` | `kantoor/motor.mjs:1152` |
