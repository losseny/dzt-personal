# MKT-22 Een video uploaden in delen

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een videobestand naar de server sturen in delen, met voortgang. Is het laatste deel binnen, dan gaat de video in de rij om uitgeschreven te worden.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** `/content`, knop Video toevoegen (`content/scherm.js:69-71`); `upload` (`content/scherm.js:81-109`) en `stuurDeel` (`content/scherm.js:111-125`).
- **Routes, functie of taak:** `POST /api/content` (`content/routes.mjs:54-65`) maakt de rij; `PUT /api/contentdeel/:id?nr=<n>` (`http`, `content/routes.mjs:139-167`) stuurt een deel. De ruwe kant loopt buiten de gewone router en zonder idempotentiebon (`server.mjs:1592-1593`).
- **Regels:**
  - Alleen mp4, mov, m4v, webm of mkv, herkend aan de extensie (`content/routes.mjs:27`, `content/routes.mjs:56-57`); hooguit 4 GB per video, anders 413 (`content/routes.mjs:25`, `content/routes.mjs:58`); samen met de originelen die er nog staan hooguit 10 GB, anders 507 (`content/routes.mjs:26`, `content/routes.mjs:59-60`). De titel is de bestandsnaam zonder extensie, hooguit 120 tekens, anders Video (`content/routes.mjs:61`).
  - Een deel is standaard 90 MB (`DZT_CONTENT_DEEL`, `content/routes.mjs:24`); de reden staat in het commentaar: de tunnel laat hooguit 100 MB per verzoek door (`content/routes.mjs:5`).
  - Een deel moet van dezelfde herkomst komen met de kop `x-dzt-deel: 1` (`content/routes.mjs:146-148`); alleen bij status `upload` (`content/routes.mjs:149`); zonder gaten: het begin van het deel mag niet voorbij wat al ontvangen is (`content/routes.mjs:150-151`); de lengte moet precies kloppen (`content/routes.mjs:152-153`, `content/routes.mjs:157`, `content/routes.mjs:159`). Hetzelfde deel opnieuw sturen mag (`content/routes.mjs:5-6`; toets `content/toets.mjs:101`).
  - Het bestand staat in `<DZT_CONTENT>/<id>/bron.<soort>`, standaard onder `C:/dzt-content` (`content/routes.mjs:23`, `content/routes.mjs:29-30`). Bij het laatste deel wordt de status `wacht` (`content/routes.mjs:162-164`).
  - Het scherm vraagt een wake lock, probeert een deel hooguit drie keer opnieuw bij een netwerkfout of 5xx met 2000 ms maal de poging ertussen; hij verwijdert de video als de upload mislukt, behalve bij 409 (`content/scherm.js:83`, `content/scherm.js:93-96`, `content/scherm.js:101-106`).
- **Gegevens:** schrijft `content_item` (`ontvangen`, `status`); schrijft het bestand op schijf.
- **Toets:** `content/toets.mjs:90`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/content'`, `http` (tak `deel`), `DEEL`, `MAX_BRON`, `MAX_SAMEN`, `SOORTEN` | `content/routes.mjs:54`, `content/routes.mjs:144`, `content/routes.mjs:24`, `content/routes.mjs:25`, `content/routes.mjs:26`, `content/routes.mjs:27` |
| De aanroep in de server | `server.mjs:1593` |
| `upload`, `stuurDeel` | `content/scherm.js:81`, `content/scherm.js:111` |
