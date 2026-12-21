# KLA-33 Nee, geen klant

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een signaal wegzetten als geen klant; het komt daarna niet terug.
- **Stand in v1:** zoals KLA-32: 404 als beide flags uit staan (`klanten/nieuw.mjs:123`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`klanten/nieuw.mjs:123`).
- **Schermen:** portaal `/portaal#feedback`, knop Nee, geen klant (`portaal/portaal.js:1718`).
- **Routes, functie of taak:** `POST /api/nieuweklantnee` (`klanten/nieuw.mjs:184-190`).
- **Regels:** een geldige sleutel (`klanten/nieuw.mjs:186`); een tweede keer verandert niets (`ON CONFLICT DO NOTHING`, `klanten/nieuw.mjs:187`); audit `klant.signaal_nee` met alleen de soort van de sleutel, niet het domein of adres (`klanten/nieuw.mjs:188`).
- **Gegevens:** schrijft `klant_signaal` (`migraties/1395-nieuwe-klant-signaal.sql:6-12`), `audit_event`.
- **Toets:** `klanten/toets-nieuw.mjs:84`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/nieuweklantnee'` | `klanten/nieuw.mjs:184` |
