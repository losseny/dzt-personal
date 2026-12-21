# KPO-28 Toegang intrekken

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar haalt de toegang van een account tot één klant weg. Blijft er geen klant over, dan gaat het account op slot en verdwijnen zijn sessies; het account en de audit blijven.
- **Stand in v1:** aan; geen flag in de route.
- **Wie:** alleen de eigenaar (`klantportaal/routes.mjs:696`).
- **Schermen:** Command, klantkaart, knop Intrekken (`app.js:9204-9205`); portaal, Instellingen, knop Intrekken (`portaal/portaal.js:1915-1917`).
- **Routes, functie of taak:** `POST /api/klanttoegang/:id/intrekken` (`klantportaal/routes.mjs:695-705`).
- **Regels:** de rij moet bestaan, anders 404 (`klantportaal/routes.mjs:699-700`). Zonder andere klant: `actief = false` alleen bij rol `klant` en alle rijen in `sessie` weg (`klantportaal/routes.mjs:701-702`). Een klantmail die al gereserveerd was, gaat daarna niet meer weg (`klantportaal/klantmail.mjs:102-104`). Audit `klantportaal.ingetrokken` (`klantportaal/routes.mjs:703`).
- **Gegevens:** schrijft `klant_toegang`, `gebruiker`, `sessie`, `audit_event`.
- **Toets:** `klantportaal/toets.mjs:142`, `klantportaal/toets-login.mjs:246`, `klantportaal/toets-klantmail.mjs:277`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanttoegang/:id/intrekken'` | `klantportaal/routes.mjs:695` |
