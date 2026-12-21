# FAC-17 De factuur-PDF maken (en de PDF-motor voor andere modules)

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een snapshot een HTML-pagina in huisstijl maken en die met Chrome zonder venster naar een PDF omzetten. De factuur kan Nederlands of Engels zijn; een creditnota, een concept en een pro forma hebben elk hun eigen kop en betaalregel. Dezelfde motor (`maakPdf`, de wachtrij, Poppins en het logo) wordt door veel andere modules gebruikt.
- **Stand in v1:** aan (`factuur_pdf.mjs`). `[gecontroleerd]`.
- **Wie:** geen eigen recht; aangeroepen door FAC-14, FAC-15 en FAC-16.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `factuurHtml(snapshot, { concept, proforma })` (`factuur_pdf.mjs:61-119`), `maakFactuurPdf` (`factuur_pdf.mjs:123`), `maakPdf` (`factuur_pdf.mjs:125-129`), `print` (`factuur_pdf.mjs:131-150`); de regels voor de PDF uit `weergaveRegels` (`facturen.mjs:111-136`).
- **Regels:**
  - Weergaveregels: uren gebundeld per taak en tarief met periode en aantal registraties; ritten gebundeld per km-tarief met aantal ritten en km; vrije, termijn- en bonregels los. Elke weergaveregel onthoudt de factuurregels erachter (`regel_ids`) (`facturen.mjs:111-136`).
  - Alle tekst wordt ge-escaped (`factuur_pdf.mjs:24-25`). Bedragen komen als centen uit de snapshot en worden alleen opgemaakt; in het Engels met punt en komma omgewisseld (`factuur_pdf.mjs:5`, `factuur_pdf.mjs:26-27`, `factuur_pdf.mjs:64`).
  - Een ongeldige datum geeft een fout in plaats van "Invalid Date" op de factuur (`factuur_pdf.mjs:28-33`).
  - Taal `en` geeft Engelse teksten, anders Nederlands; een oude snapshot zonder taal is Nederlands (`factuur_pdf.mjs:45-59`, `factuur_pdf.mjs:63`).
  - Bij `verlegd_eu` en `export` een vaste btw-tekst (`factuur_pdf.mjs:35-44`, `factuur_pdf.mjs:114`).
  - Concept: watermerk CONCEPT of DRAFT en geen nummer; creditnota: geen betaalregel; factuur: de betaalregel met vervaldatum, IBAN, BIC en nummer (`factuur_pdf.mjs:93`, `factuur_pdf.mjs:95`, `factuur_pdf.mjs:115`).
  - A4 met marges op elke pagina; een regel breekt niet over twee pagina's (`factuur_pdf.mjs:70`, `factuur_pdf.mjs:83`).
  - Lettertype Poppins en het logo uit `offertekit/assets` (`factuur_pdf.mjs:18-21`, `factuur_pdf.mjs:94`).
  - Chrome wordt alleen gezocht op twee vaste Windows-paden; zonder Chrome een fout (`factuur_pdf.mjs:22`, `factuur_pdf.mjs:132`).
  - Eén PDF tegelijk via een wachtrij; een fout houdt de wachtrij niet tegen (`factuur_pdf.mjs:121-129`).
  - Per PDF een tijdelijke map met een eigen Chrome-profiel; na 60 seconden wordt Chrome met zijn kinderprocessen gestopt; de map wordt opgeruimd en een fout daarbij genegeerd (`factuur_pdf.mjs:133-149`).
- **Gegevens:** geen tabellen.
- **Toets:** `toets.mjs:888-891` (echte PDF); `toets.mjs:893-901` (taal); `huisstijl/toets.mjs:19` (gebruik door Huisstijl).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `factuurHtml`, `maakPdf`, `print` | `factuur_pdf.mjs:61`, `factuur_pdf.mjs:125`, `factuur_pdf.mjs:131` |
| `weergaveRegels` | `facturen.mjs:113` |
| `CHROME` | `factuur_pdf.mjs:22` |
