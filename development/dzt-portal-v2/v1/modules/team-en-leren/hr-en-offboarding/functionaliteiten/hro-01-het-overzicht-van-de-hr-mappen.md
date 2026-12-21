# HRO-01 Het overzicht van de HR-mappen

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet alle mappen (een per medewerker) met per map het aantal items, het aantal open items, de eerstvolgende deadline en de stand op één regel. Daaronder de collega's met een account die nog geen map hebben, elk met een knop Map maken.
- **Stand in v1:** aan; geen vlag in de route (`hr/routes.mjs:43-61`).
- **Wie:** alleen de eigenaar (`hr/routes.mjs:30`); zie HRO-13.
- **Schermen:** portaal `/#hr` (`hrScherm`, `portaal/portaal.js:2616-2647`; router `portaal/portaal.js:2795`).
- **Routes, functie of taak:** `GET /api/hr` (`hr/routes.mjs:43`).
- **Regels:**
  - De mappen staan op volgorde: eerst wie actief is, dan op naam (`hr/routes.mjs:46`).
  - De telling per map komt uit `hr_item` zonder weggehaalde items; open is de status `open` of `lopend`; de eerstvolgende is de vroegste deadline van een open item (`hr/routes.mjs:47-57`).
  - Collega's zonder map: actieve accounts met een rol buiten `agent`, `kantoorscherm` en `klant` zonder rij in `hr_medewerker` (`hr/routes.mjs:27`, `hr/routes.mjs:49-50`).
  - De stand per map komt uit de cijfers van HRO-10 (`hr/routes.mjs:58-59`).
  - Het antwoord noemt ook de soorten mappen (`soorten_mappen`, `hr/routes.mjs:60`).
  - Het scherm toont per kaart naam, soort, "Uit dienst" bij een niet-actieve medewerker, functie, start en eind, de telling en de stand (`portaal/portaal.js:2619-2626`); bij nul items "Nog leeg" (`portaal/portaal.js:2624`).
  - Onderaan staat de tekst dat alleen de eigenaar dit ziet en dat Claude kan schrijven als hij dat vraagt (`portaal/portaal.js:2646`).
- **Gegevens:** leest `hr_medewerker`, `hr_item`, `gebruiker`; via de cijfers de bronnen van HRO-10.
- **Toets:** `hr/toets.mjs:99` (collega zonder map als voorstel), `hr/toets.mjs:150-151` (stand en telling in het overzicht).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/hr'`, `GEEN_TEAM`, `hrScherm` | `hr/routes.mjs:43`, `hr/routes.mjs:27`, `portaal/portaal.js:2616` |
