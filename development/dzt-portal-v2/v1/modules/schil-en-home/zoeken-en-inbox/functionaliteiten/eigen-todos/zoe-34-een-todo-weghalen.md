# ZOE-34 Een todo weghalen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt een todo van zijn lijst.
- **Stand in v1:** aan.
- **Wie:** de eigen kring; alleen de eigen todo (`eigentodo/routes.mjs:47-49`).
- **Schermen:** de knop × in een regel van het paneel Mijn todo's op Home (`portaal/portaal.js:1001`).
- **Routes, functie of taak:** `DELETE /api/eigentodo/:id` (`eigentodo/routes.mjs:46-51`).
- **Regels:**
  - Een todo die niet bestaat of van een ander is: 404 (`eigentodo/routes.mjs:48`, `eigentodo/routes.mjs:23`).
  - De rij wordt echt gewist; er is geen prullenbak en geen regel in de audit (`eigentodo/routes.mjs:49`).
  - Het scherm vraagt geen bevestiging (`portaal/portaal.js:1001`).
- **Gegevens:** wist een rij uit `eigen_todo`.
- **Toets:** `eigentodo/toets.mjs` (regel 32: een ander kan hem niet weghalen). Het weghalen van een eigen todo via deze route heeft in de koppen van de toets geen eigen blok `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DELETE /api/eigentodo/:id` | `eigentodo/routes.mjs:46` |
