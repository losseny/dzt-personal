# LRN-51 De vaste link van een kennisartikel

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk artikel heeft één vaste link `https://portal.dztechnologies.dev/kennis/<id>`. Mail, tickets, zoeken en de koppeling geven die link; de server stuurt hem door naar de plek waar Learning op dat adres woont.
- **Stand in v1:** aan, op elk adres, voor de adresfilters en zonder login (`server.mjs:1328-1330`) `[gecontroleerd]`.
- **Wie:** iedereen met de link; lezen van het artikel daarna volgt LRN-40.
- **Schermen:** geen eigen scherm; het doel is `#kennis/<id>` in Learning.
- **Routes, functie of taak:** `GET /kennis/<id>` (302, `server.mjs:1329-1330`); `KENNIS_LINK`, `kennisLink`, `kennisDoel` (`learning/link.mjs:3-11`).
- **Regels:** het id is 32 hex (`server.mjs:1329`). Op `learning.` naar `/#kennis/<id>`, op het portaal naar `/learning#kennis/<id>`, elders naar het portaal (`learning/link.mjs:7-11`). Geen cache (`server.mjs:1330`).
- **Gegevens:** geen.
- **Toets:** `klus/toets.mjs` gebruikt `kennisDoel` (module Service); in `learning/` geen eigen blok gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KENNIS_LINK`, `kennisLink`, `kennisDoel` | `learning/link.mjs:3`, `learning/link.mjs:4`, `learning/link.mjs:7` |
| De doorsturing | `server.mjs:1329` |
