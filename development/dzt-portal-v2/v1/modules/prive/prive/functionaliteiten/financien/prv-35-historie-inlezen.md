# PRV-35 Financiën: historie uit Excel of CSV inlezen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** oude inkomsten en uitgaven uit een Excel- of CSV-bestand inlezen voor de maanden vóór de bankimport. Eerst een voorbeeld,
  pas op bevestiging opslaan.
- **Stand in v1:** achter de flag `cc.financien` (true, `migraties/941-financien.sql:87`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#financien`, Instellingen en historie: bestand kiezen, voorbeeld met de eerste 30 regels en de knop om de nieuwe
  regels op te slaan (`financien/scherm.js:196-210`, `financien/scherm.js:218-220`).
- **Routes, functie of taak:** `POST /api/financienhistorie` (`financien/routes.mjs:169-207`); `leesBestand` en `leesDatum` uit
  `urenimport.mjs` (`financien/routes.mjs:18`, module Uren).
- **Regels:**
  - Body tot 4 200 000 bytes (`server.mjs:1621`); bestandsnaam hooguit 200 tekens (`financien/routes.mjs:171`).
  - Een kopregel met `Datum` of `date` is verplicht, net als een kolom Bedrag; de andere kolommen op naam (`financien/routes.mjs:174-178`).
  - Hooguit 5000 regels (`financien/routes.mjs:180`).
  - Een regel zonder leesbare datum of bedrag, of met bedrag nul, krijgt de stand `fout` (`financien/routes.mjs:187`).
  - Elke regel krijgt een sleutel (sha256 met volgnummer); een sleutel die er al staat heet `bestaat` (`financien/routes.mjs:188-196`).
  - Zonder `opslaan: true` alleen het voorbeeld, hooguit 200 regels terug (`financien/routes.mjs:199`).
  - Opslaan schrijft de import met de sha256 van het bestand en alleen de nieuwe regels (`financien/routes.mjs:200-204`); audit
    `financien.historie` met tellingen en sha256 (`financien/routes.mjs:205`).
  - Geen bon (`server.mjs:1116`).
- **Gegevens:** schrijft `finance.historie_import`, `finance.historie`.
- **Toets:** `financien/toets.mjs:305`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/financienhistorie'` | `financien/routes.mjs:169` |
| `histInvoer` | `financien/scherm.js:197` |
