# NAR-09 De Notion-client met herhaalpogingen

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vraag aan Notion loopt via één client die bij drukte, een storing aan de kant van Notion of een netwerkfout wacht en
  het opnieuw probeert.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakClient` (`notion-archief/archiveer.mjs:21-36`), geëxporteerd.
- **Regels:**
  - Hooguit zes pogingen (`notion-archief/archiveer.mjs:23`).
  - Elke vraag heeft een wachttijd van 60 seconden (`notion-archief/archiveer.mjs:26`); kopregels `authorization`, `notion-version`
    `2025-09-03` en `content-type` (`notion-archief/archiveer.mjs:16`, `notion-archief/archiveer.mjs:27`).
  - Een netwerkfout of verlopen wachttijd: wachten 2 seconden maal het nummer van de poging (`notion-archief/archiveer.mjs:28`).
  - Status 429 of 500 en hoger: wachten zo lang als `retry-after` zegt, anders 2 seconden maal het nummer van de poging
    (`notion-archief/archiveer.mjs:29`).
  - Een andere status buiten 2xx: meteen een fout met de code `notion_<status>` (`notion-archief/archiveer.mjs:31`).
  - Na zes mislukte pogingen: fout `notion_onbereikbaar` (`notion-archief/archiveer.mjs:34`).
  - Een antwoord dat geen JSON is, geeft een leeg object (`notion-archief/archiveer.mjs:30`).
  - De client wordt ook gebruikt voor `POST /v1/search`, `GET /v1/blocks/<id>/children`, `GET /v1/comments` en `GET /v1/pages/<id>`
    (`notion-archief/archiveer.mjs:99`, `notion-archief/archiveer.mjs:43`, `notion-archief/archiveer.mjs:78`, `notion-archief/archiveer.mjs:136`).
    Het downloaden van bestanden gaat er niet via en heeft geen herhaalpoging (`notion-archief/archiveer.mjs:85-92`).
  - De client doet alleen wat de ronde vraagt; de ronde vraagt alleen lezende eindpunten (`POST /v1/search` is een zoekvraag)
    (`notion-archief/archiveer.mjs:11`).
- **Gegevens:** geen.
- **Toets:** `notion-archief/toets.mjs:84-87` (één keer 429, daarna het antwoord). De zes pogingen en `notion_onbereikbaar` worden niet
  getoetst.
- **Zekerheid:** `[gecontroleerd]`. Zoeken op `maakClient` in de `.mjs`-bestanden van de repo geeft alleen treffers in
  `notion-archief/archiveer.mjs` en `notion-archief/toets.mjs`: geen andere module gebruikt deze client.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakClient` | `notion-archief/archiveer.mjs:21` |
| `VERSIE` | `notion-archief/archiveer.mjs:16` |
