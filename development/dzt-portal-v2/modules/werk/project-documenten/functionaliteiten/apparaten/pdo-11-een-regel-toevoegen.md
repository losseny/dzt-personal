# PDO-11 Een regel toevoegen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een apparaat, document of toegangsregel aan de documentatie van een project toevoegen, met plek, beugel, merk, model, serie, IP, login, wachtwoord, link, notitie en stand.
- **Stand in v1:** aan (`werk/projectdoc.mjs:321-331`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:322`, `server.mjs:342`).
- **Schermen:** Werk `#doc/<project>`: knop + Regel op het oude scherm (`werk/scherm.js:2384`), + Toevoegen in een lijst van een tegel (`werk/scherm.js:2418`), + Toegang (`werk/scherm.js:2604`); het formulier `docBlad` (`werk/scherm.js:3136-3170`).
- **Routes, functie of taak:** `POST /api/projectdoc/:id` (`werk/projectdoc.mjs:321`); keuring `keurRij` (`werk/projectdoc.mjs:59-83`).
- **Regels:** soort uit `SOORTEN` en naam verplicht (`werk/projectdoc.mjs:61`, `werk/projectdoc.mjs:69`); stand uit `STANDEN` (`werk/projectdoc.mjs:19`, `werk/projectdoc.mjs:62`); de lengte per veld uit `VELDEN` (`werk/projectdoc.mjs:20`, `werk/projectdoc.mjs:63-68`); link alleen `https://` (`werk/projectdoc.mjs:72-76`); `punt_id` moet een plek van hetzelfde project zijn (`werk/projectdoc.mjs:80`, `werk/projectdoc.mjs:171`, `werk/projectdoc.mjs:325`); `bewaakt` true of false (`werk/projectdoc.mjs:81`). Het wachtwoord hooguit 200 tekens en versleuteld met de kluis, met het project als context (`werk/projectdoc.mjs:45`, `werk/projectdoc.mjs:185-186`); zonder sleutel 503 (`werk/projectdoc.mjs:53`). Audit `projectdoc.nieuw` met project en soort (`werk/projectdoc.mjs:329`). Het formulier biedt bij een toegangsregel de manieren Neryx, RustDesk, TeamViewer, RDP, Zscaler, AnyDesk en VPN aan (`werk/scherm.js:3140`). Een nieuwe regel kan niet zonder verbinding wachten (`werk/offline.js:29-36`).
- **Gegevens:** schrijft `projectdoc`; leest `project`, `projectdoc_punt`.
- **Toets:** `werk/toets-projectdoc.mjs:65`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurRij`, `wachtwoordVan`, `maakKluis`, `'POST /api/projectdoc/:id'`, `docBlad` | `werk/projectdoc.mjs:59`, `werk/projectdoc.mjs:185`, `werk/projectdoc.mjs:48`, `werk/projectdoc.mjs:321`, `werk/scherm.js:3136` |
