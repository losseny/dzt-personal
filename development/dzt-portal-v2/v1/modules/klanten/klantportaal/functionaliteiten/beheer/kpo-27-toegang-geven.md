# KPO-27 Iemand toegang geven

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar geeft een e-mailadres toegang tot het portaal van een klant. Bestaat er nog geen account, dan maakt de route een account met rol `klant`. Er gaat geen mail uit; daarna maakt de eigenaar een link of stuurt de uitnodiging per mail.
- **Stand in v1:** aan; geen flag in de route (`klantportaal/routes.mjs:680-693`).
- **Wie:** alleen de eigenaar (`klantportaal/routes.mjs:681`).
- **Schermen:** Command, klantkaart, formulier Toegang geven (`app.js:9174-9178`); portaal, Instellingen, Iemand toegang geven (`portaal/portaal.js:1921-1930`).
- **Routes, functie of taak:** `POST /api/klanttoegang` (`klantportaal/routes.mjs:680-693`).
- **Regels:** een geldig adres; nooit een adres op het domein van DZT (`klantportaal/routes.mjs:683-684`). Naam 2 tot 80 tekens; de klant moet bestaan (`klantportaal/routes.mjs:685-686`). Een adres van een ander soort account wordt nooit een klantaccount: 409 (`klantportaal/routes.mjs:687-688`). Een bestaand klantaccount krijgt er een klant bij; dubbel doet niets (`klantportaal/routes.mjs:690`). Een bestaand klantaccount dat op slot staat (`actief` false), wordt niet weer actief gezet (`klantportaal/routes.mjs:687-690`). Audit `klantportaal.toegang` (`klantportaal/routes.mjs:691`).
- **Gegevens:** schrijft `gebruiker`, `klant_toegang`, `audit_event`.
- **Toets:** `klantportaal/toets.mjs:142`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanttoegang'`, `EMAIL` | `klantportaal/routes.mjs:680`, `klantportaal/routes.mjs:53` |
