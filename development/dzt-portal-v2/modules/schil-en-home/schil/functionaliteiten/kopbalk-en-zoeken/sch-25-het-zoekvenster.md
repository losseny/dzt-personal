# SCH-25 Het zoekvenster: zoeken door het portaal

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een venster over de pagina met een zoekveld. Links staan de treffers (de beste eerst, daarna per soort), rechts op de computer een voorbeeld van de gekozen treffer met Openen. Filteren kan per soort.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** wie de zoekknop heeft (SCH-24); de server beslist wat iemand ziet.
- **Schermen:** de `dialog.zv` op elke pagina van het portaal (`dzt-schil.js:1243`).
- **Routes, functie of taak:** `GET /api/zoek?q=<tekst>&team=1[&module=<soort>]` (`dzt-schil.js:1229`; module zoeken-en-inbox); `GET /api/profielen` voor de foto's (`dzt-schil.js:1263`; module profiel-en-team); `GET /api/werkklant/<id>/logo` (`dzt-schil.js:1098`; module service). `zoekVenster` (`dzt-schil.js:1081-1267`).
- **Regels:** zoeken begint bij twee tekens, 140 ms na de laatste toets (`dzt-schil.js:1222`, `dzt-schil.js:1226`); de zoektekst gaat met ten hoogste 100 tekens naar de server (`dzt-schil.js:1229`). Een antwoord van een oudere zoekopdracht wordt genegeerd (`dzt-schil.js:1225`, `dzt-schil.js:1230`). Status 429 geeft de tekst over te veel zoekopdrachten; een netwerkfout de tekst dat zoeken alleen online werkt (`dzt-schil.js:1231`, `dzt-schil.js:1233`). Een treffer wordt alleen een link bij een eigen pad, een hash of `https://`; iets anders wordt `#` (`dzt-schil.js:1092`); een hash opent onder `/werk` (`dzt-schil.js:1092`); een `https://`-link opent in een nieuw tabblad (`dzt-schil.js:1116`, `dzt-schil.js:1126`). Pijltjes kiezen, Enter opent, Escape sluit (`dzt-schil.js:1246-1249`). Is er van een soort meer dan getoond, dan staat er een knop om alleen die soort te tonen (`dzt-schil.js:1211`). Sluiten duurt 180 ms, of 0 bij minder beweging of in de lichte stand (`dzt-schil.js:1105`). Het veld krijgt alleen op een toestel met muis meteen de focus (`dzt-schil.js:1265`). Het commentaar zegt dat hier niets wordt gefilterd of bewaard (`dzt-schil.js:1079`).
- **Gegevens:** geen eigen gegevens.
- **Toets:** geen toets gevonden voor het venster; `zoek/toets.mjs` is niet gelezen (module zoeken-en-inbox).
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de route `/api/zoek` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zoekVenster` | `dzt-schil.js:1081` |
| `zoek`, `teken` | `dzt-schil.js:1222`, `dzt-schil.js:1196` |
| `doel`, `rij`, `tekenVoorbeeld` | `dzt-schil.js:1092`, `dzt-schil.js:1124`, `dzt-schil.js:1108` |
| de stijl `.zv` | `dzt-app.css:432` |
