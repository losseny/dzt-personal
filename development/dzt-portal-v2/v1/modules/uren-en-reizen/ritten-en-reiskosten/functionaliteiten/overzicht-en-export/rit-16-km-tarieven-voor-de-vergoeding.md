# RIT-16 Km-tarieven voor de vergoeding

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het tarief per km dat een medewerker krijgt, per vervoer (eigen auto, auto van de zaak, anders), met een ingangsdatum. Een tarief wordt alleen toegevoegd, nooit overschreven.
- **Stand in v1:** aan; geen flag (`ritten.mjs:436-449`).
- **Wie:** lezen met `rit.overzicht` (`ritten.mjs:437`); toevoegen met `tarief.schrijven` (`ritten.mjs:442`). Rechten die met `tarief.` beginnen houdt alleen het account van de eigenaar (`server.mjs:321-322`, `server.mjs:524`).
- **Schermen:** Command, Instellingen › Tarieven, de kaart Kilometervergoeding (medewerker) (`app.js:3172-3176`, `app.js:1965-1984`). Ritten en bonnen linkt ernaar (`ritten/schermen.js:146`).
- **Routes, functie of taak:** `GET /api/rittarieven` (`ritten.mjs:436`), `POST /api/rittarieven` (`ritten.mjs:441`); het tarief van een dag: `TARIEF_OP` (`ritten.mjs:144`).
- **Regels:**
  - Vervoer `eigen_auto`, `zaak_auto` of `anders` (`ritten.mjs:443`, `migraties/016-ritten.sql:32`).
  - 0 tot en met 500 hele centen per km (`ritten.mjs:444`); het scherm weigert boven 500 (`app.js:1977`).
  - Het geldende tarief is het laatst ingegane op of voor de datum van de rit; bij gelijke datum het hoogste id (`ritten.mjs:144`).
  - De database staat geen wijziging of verwijdering toe (`migraties/016-ritten.sql:38`).
  - Er is geen standaardwaarde (`migraties/016-ritten.sql:28-29`).
  - Audit `rit.tarief` (`ritten.mjs:447`).
- **Gegevens:** schrijft en leest `rit_tarief`.
- **Toets:** `toets.mjs:2078-2080` (finance 403, toevoegen, tarief met ingangsdatum).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/rittarieven'`, `TARIEF_OP`, `kmTariefKaart`, `tarievenTab` | `ritten.mjs:441`, `ritten.mjs:144`, `app.js:1965`, `app.js:3172` |
