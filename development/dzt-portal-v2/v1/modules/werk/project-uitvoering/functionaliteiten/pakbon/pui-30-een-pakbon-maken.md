# PUI-30 Een pakbon maken

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar legt een pakbon vast met een eigen nummer; de PDF komt in Reports bij het project en daarmee in Mijn DZT.
- **Stand in v1:** alleen de eigenaar; ieder ander 404 (`pakbon/pakbon.mjs:116`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`pakbon/pakbon.mjs:89`).
- **Schermen:** knop Maak pakbon op `/pakbon#<project>`, met een bevestiging; daarna opent de PDF of komt er een knop Open pdf in de melding (`pakbon/scherm.js:58-71`).
- **Routes, functie of taak:** `POST /api/pakbonnen/:id` (`pakbon/pakbon.mjs:114-144`); `regelsUit` (`pakbon/pakbon.mjs:51-61`), `pakbonHtml` (`pakbon/pakbon.mjs:73-86`).
- **Regels:**
  - 1 tot 200 regels; per regel een omschrijving van 1 tot 300 tekens (een bedrag gaat eruit), artikelcode hooguit 60, aantal een heel getal van 1 tot 100000, serienummers hooguit 2000 tekens (`pakbon/pakbon.mjs:25`, `pakbon/pakbon.mjs:51-60`).
  - Datum JJJJ-MM-DD, hooguit een jaar terug en een maand vooruit; standaard vandaag in Amsterdam (`pakbon/pakbon.mjs:120-123`).
  - Taal `nl` of `en`, standaard die van de klant; afleveradres hooguit 500, opmerking hooguit 2000 tekens (`pakbon/pakbon.mjs:124-128`).
  - Nummer `PB-<jaar><volgnummer>` met drie cijfers, doorlopend per jaar van de datum, onder een slot voor de duur van de transactie (`pakbon/pakbon.mjs:129-133`).
  - De PDF komt in `klant_document` (soort `rapport`, bron `pakbon`, titel `Pakbon <nummer> <project>` of `Packing slip …`); zicht `openbaar` (`pakbon/pakbon.mjs:137-138`, `pakbon/pakbon.mjs:71`, `migraties/1430-klantstand-en-zicht.sql:16`).
  - Nooit een bedrag, een marge of een leverancier (commentaar `pakbon/pakbon.mjs:8`). Een pakbon ligt vast: de app heeft geen UPDATE of DELETE behalve `document_id` en later `getekend_*` (`migraties/1301-pakbon.sql:24-27`, `migraties/1313-pakbon-getekend.sql:7-9`).
  - Audit `document.opgeslagen` en `pakbon.gemaakt` (`pakbon/pakbon.mjs:141-142`).
  - Er gaat niets naar de klant of naar Gmail (commentaar `pakbon/pakbon.mjs:10`).
- **Gegevens:** schrijft `pakbon`, `klant_document`.
- **Toets:** `pakbon/toets.mjs:73`, `pakbon/toets.mjs:121`, `pakbon/toets.mjs:26` (Engels).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/pakbonnen/:id'`, `regelsUit`, `pakbonHtml`, `pakbonTitel` | `pakbon/pakbon.mjs:114`, `pakbon/pakbon.mjs:51`, `pakbon/pakbon.mjs:73`, `pakbon/pakbon.mjs:71` |
