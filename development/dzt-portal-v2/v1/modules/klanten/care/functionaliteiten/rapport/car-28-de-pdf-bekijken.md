# CAR-28 De PDF bekijken

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PDF van het rapport zoals hij nu zou worden, in een nieuw venster; niet bewaard. Twee pagina's in huisstijl: kop met nummer en datum, opening, vier cijfers, wat we deden, uren en team, op pagina 2 de opgeloste meldingen, de stand van het systeem, de werkpunten en een vraag om een cijfer.
- **Stand in v1:** aan (`care/rapport.mjs:549-557`). `[gecontroleerd]`.
- **Wie:** `magBij` (`care/rapport.mjs:551`).
- **Schermen:** `/carerapport#<id>`, knop Bekijk PDF; is er iets niet bewaard, dan eerst bewaren en daarna het venster vullen (`care/rapport-scherm.js:150-151`).
- **Routes, functie of taak:** `GET /api/carerapporten/:id/pdf` (`care/rapport.mjs:550`); `rapportHtml` (`care/rapport.mjs:281-337`) met de stijl `care/rapport.css` (`care/rapport.mjs:34`).
- **Regels:** de laatste 5 PDF's blijven per proces in het geheugen, op sleutel id en `row_version` (`care/rapport.mjs:454`, `care/rapport.mjs:551-555`). De naam is `Care-rapport_<periode>.pdf` (`care/rapport.mjs:556`). Alle tekst wordt ge-escaped (`care/rapport.mjs:36`, `care/rapport.mjs:280`). Vaste teksten in je-vorm, u-vorm en Engels, per maand met "maand" in plaats van "kwartaal" (`care/rapport.mjs:55-97`). Het contactblok gebruikt `CONTACT` met een vast e-mailadres en telefoonnummer (`care/rapport.mjs:98`; niet overgenomen).
- **Gegevens:** leest `care_rapport`.
- **Toets:** `care/toets-rapport.mjs:68`.
- **Zekerheid:** `[gecontroleerd]`; `maakPdf`, `ASSETS` en `POPPINS` uit `factuur_pdf.mjs` zijn niet gelezen; `care/rapport.css` is alleen op de kop gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/carerapporten/:id/pdf'`, `pdfCache`, `rapportHtml`, `T`, `tekstVan` | `care/rapport.mjs:550`, `care/rapport.mjs:454`, `care/rapport.mjs:281`, `care/rapport.mjs:56`, `care/rapport.mjs:97` |
