# WNL-13 Een toestel inrichten en de schakelaars van locatie zetten

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server maakt de beheerder een sleutel voor een toestel (de telefoon die de seintjes stuurt), trekt die in, zet de aanwezigheid op uit, schaduw of aan, zet de herinnering bij aankomst op kantoor aan of uit en ziet de stand.
- **Stand in v1:** aan, alleen als opdracht op de server: `npm run locatie` (`package.json:141`). Het portaal zelf kan beleid en sleutels niet wijzigen (`scripts/locatie.mjs:1`).
- **Wie:** wie het script op de server draait; het opent de database met de rol eigenaar (`scripts/locatie.mjs:25`). De runtime-rol `dzt_uren` mag `locatie_beleid` en `locatie_toestel` niet wijzigen (`migraties/701-locatie-aanwezig.sql:23-24`).
- **Schermen:** geen scherm; uitvoer in de opdrachtregel.
- **Routes, functie of taak:** geen route; het script `scripts/locatie.mjs:1-49`.
- **Regels:**
  - Toegestane vormen: `stand`, `aan|schaduw|uit aanwezig`, `aan|uit kantoor.herinnering`, `sleutel nieuw <label>` en `sleutel intrekken <id>`; elke andere vorm toont de gebruiksregel en stopt met code 1 (`scripts/locatie.mjs:13-23`).
  - `aan|schaduw|uit aanwezig` zet `locatie_beleid`; `uit` wist ook de stand in `locatie_aanwezig` (`scripts/locatie.mjs:27-29`).
  - `aan|uit kantoor.herinnering` zet die sleutel in `locatie_beleid` (`scripts/locatie.mjs:20`, `scripts/locatie.mjs:28`).
  - `sleutel nieuw`: 32 willekeurige bytes als base64url; in de database alleen de SHA-256; de sleutel verschijnt één keer, voor de kop `X-DZT-Toestel` (`scripts/locatie.mjs:31-34`, `locatie/kern.mjs:58`). Label 1 tot 40 tekens (`scripts/locatie.mjs:21`, `migraties/701-locatie-aanwezig.sql:10`).
  - `sleutel intrekken`: `actief` op false en de stand wordt gewist, van welk toestel hij ook kwam (`scripts/locatie.mjs:36-39`).
  - Na elke opdracht: de stand van `aanwezig` en van de herinnering, de huidige stand met "sinds", of rust nu zou gelden en de toestellen met id, label en of ze zijn ingetrokken (`scripts/locatie.mjs:41-48`).
- **Gegevens:** schrijft `locatie_beleid`, `locatie_toestel`, `locatie_aanwezig` (wissen); leest die drie.
- **Toets:** `locatie/toets.mjs:113` (het blok over het script).
- **Zekerheid:** `[gecontroleerd]`. Het script staat in `scripts/`, dat volgens de indeling bij de module uitrol-en-bewaking hoort.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De keuring van de opdracht | `scripts/locatie.mjs:18` |
| Beleid, sleutel maken en intrekken | `scripts/locatie.mjs:27-40` |
| De stand tonen | `scripts/locatie.mjs:41-48` |
