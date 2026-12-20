# SRV-11 Antwoord zonder aanmelding of zonder account

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat iemand krijgt die niet is aangemeld of geen actief account heeft: een inlogpagina, een pagina Geen toegang of een fout als JSON.
- **Stand in v1:** aan.
- **Wie:** iedereen zonder geldige identiteit of zonder actief account.
- **Schermen:** `login.html` (module identiteit), `klantportaal/login.html` (module klantportaal) en een pagina die in `server.mjs` zelf staat (`server.mjs:1505-1507`).
- **Routes, functie of taak:** het blok na de identiteit (`server.mjs:1487-1510`); `LOGIN_MELDING` (`server.mjs:1251-1259`).
- **Regels:**
  - Geen identiteit op `KLANT`, een GET buiten `/api/`: 401 met de inlogpagina van Mijn DZT (`server.mjs:1492`). Een toestel met een persoonlijke offertelink ziet eerst alleen die offerte (`server.mjs:1488-1491`).
  - Geen identiteit op de adressen met Google-login (niet Learning, Werk, Sales, portaal, klant), een GET buiten `/api/` en niet `onbereikbaar`: 401 met `login.html`, waarin `{{melding}}` wordt vervangen door een vaste tekst uit `LOGIN_MELDING` op de sleutel uit `?login=` (`server.mjs:1494-1495`). De tekst komt nooit uit de adresbalk (`server.mjs:1250`).
  - Anders 401 `niet aangemeld` of 503 `aanmelden kan nu niet worden gecontroleerd` (`server.mjs:1496`).
  - Wel aangemeld maar geen actief account: bij een GET buiten `/api/` met `text/html` in `accept` en niet op `KLANT` een pagina Geen toegang met 403 die `/opslot.js` laadt; anders 403 als JSON (`server.mjs:1499-1509`). De tekst van de pagina noemt een voornaam (namen niet overgenomen).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:229-230` (401 en 403 op `/api/ik`).
- **Zekerheid:** `[gecontroleerd]`. Wat `opslot.js` op het toestel doet hoort bij module identiteit.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LOGIN_MELDING` | `server.mjs:1251` |
| Antwoord zonder identiteit | `server.mjs:1487-1497` |
| Pagina Geen toegang | `server.mjs:1504-1508` |
