# FAC-12 Klantgegevens vanaf de factuur

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vanaf een conceptfactuur de factuurgegevens van de klant aanpassen: juridische naam, factuuradres, btw-nummer, KvK, factuurmail, btw-behandeling en taal. Het geldt voor alle facturen van die klant; een concept volgt de nieuwe btw-behandeling.
- **Stand in v1:** aan (`facturen.mjs:379-397`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:382`). De route schrijft in de tabel `klant`, met het geldrecht in plaats van het recht op stamdata (`facturen.mjs:379-380`).
- **Schermen:** knop Klantgegevens naast de klant op een concept (`sales/schermen.js:1985`); het venster (`sales/schermen.js:2073-2095`).
- **Routes, functie of taak:** `PUT /api/facturen/:id/klant` (`facturen.mjs:381`).
- **Regels:**
  - De factuur wordt vergrendeld gelezen; bestaat hij niet, dan 404 (`facturen.mjs:383-384`).
  - Elk veld is leeg of tekst met een maximum: juridische naam 200, factuuradres 500, btw-nummer 30, KvK 20, factuurmail 300; leeg wordt null (`facturen.mjs:385-386`).
  - Juridische naam minstens 2 tekens; factuurmail een geldig adres, hooguit vijf met komma's (`facturen.mjs:387-388`, `hulp.mjs:38`).
  - Btw-behandeling en taal (`nl` of `en`) zijn verplicht (`facturen.mjs:389-390`).
  - Alle zeven velden worden overschreven, ook met null (`facturen.mjs:391-392`).
  - Is de factuur een concept, dan krijgt hij de btw-behandeling en het tarief, alleen als die anders is (`facturen.mjs:393-394`). Een uitgegeven factuur blijft zoals hij is; de route weigert dan niet.
  - Audit `klant.factuurgegevens` (`facturen.mjs:395`).
- **Gegevens:** schrijft `klant`, `factuur`.
- **Toets:** `toets.mjs:625-634`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/facturen/:id/klant'` | `facturen.mjs:381` |
| `klantGegevensVenster` | `sales/schermen.js:2073` |
| Dezelfde velden bij de klant | `server.mjs:843-873` (module Klanten) |
