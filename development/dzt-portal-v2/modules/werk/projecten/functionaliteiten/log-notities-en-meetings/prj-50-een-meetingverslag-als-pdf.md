# PRJ-50 Een meetingverslag als PDF

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een meeting een PDF in DZT-stijl: intern (afspraken en notities, Nederlandse koppen) of voor de klant (alleen de afspraken, Engels). Een regel, geen AI.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectnotitie.mjs:165`).
- **Wie:** `werk.gebruiken` en `notitie.schrijven`, nooit de agent; niet de privé-notitie van een ander (`werk/projectnotitie.mjs:165-168`).
- **Schermen:** Werk, projectpagina, Meetings: per meeting de knoppen Verslag (PDF) en Voor de klant (afspraken, Engels) (`werk/scherm.js:3612-3613`).
- **Routes, functie of taak:** `GET /api/projectmeetingrapport/:id` (met `?klant=1`) (`werk/projectnotitie.mjs:164-173`); `meetingHtml` en `meetingBlokken` (`werk/meetingrapport.mjs:11-23`, `werk/meetingrapport.mjs:38-80`); `maakPdf` (`factuur_pdf.mjs`).
- **Regels:**
  - De tekst wordt in blokken gelezen: een kop "Afspraak met de klant (<plek>) · uu:mm" met een regel "Punt:", of "Notities (<onderwerp>) · uu:mm · <naam>"; tekst zonder kop is een notitieblok (`werk/meetingrapport.mjs:7-8`, `werk/meetingrapport.mjs:11-23`).
  - Voor de klant valt elk notitieblok weg (`werk/meetingrapport.mjs:43`). Regels met een streepje worden een opsomming; alle tekst wordt ge-escaped (`werk/meetingrapport.mjs:6`, `werk/meetingrapport.mjs:26-36`).
  - Bestandsnaam `meetingverslag-` of `meeting-report-` met de projectnaam en de dag (`werk/projectnotitie.mjs:171`). A4 (`werk/meetingrapport.mjs:51`).
- **Gegevens:** leest `notitie`, `project`, `klant`.
- **Toets:** `werk/toets-projectdoc.mjs:496-500`; de zelfcontrole `node werk/meetingrapport.mjs` (`werk/meetingrapport.mjs:83-96`) staat in de keten (`package.json:18`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectmeetingrapport/:id'`, `meetingHtml`, `meetingBlokken` | `werk/projectnotitie.mjs:164`, `werk/meetingrapport.mjs:38`, `werk/meetingrapport.mjs:11` |
