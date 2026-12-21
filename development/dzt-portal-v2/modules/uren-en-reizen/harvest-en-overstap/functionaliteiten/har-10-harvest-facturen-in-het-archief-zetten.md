# HAR-10 Harvest-facturen in het archief zetten

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle facturen uit Harvest, ook concepten en oude jaren, komen in de tabel `harvest_factuur`, bijgewerkt op `harvest_id`. Het hele antwoord van de API blijft bewaard.
- **Stand in v1:** aan; draait aan het eind van elke import (HAR-01), in de ronde `harvest-facturen` (HAR-11) en bij het afkoppelen (HAR-15).
- **Wie:** de import, de ronde, het script.
- **Schermen:** geen scherm in deze module; het archief verschijnt in Facturen, Orders en Financiën (zie [koppelingen](../koppelingen.md)).
- **Routes, functie of taak:** `importeerFacturen` (`harvest.mjs:174-189`), `factuurRij` (`harvest.mjs:161-168`).
- **Regels:** gelezen uit `/invoices?per_page=2000` (`harvest.mjs:176`). Bedragen gaan via `parseEur` naar centen als tekst (`harvest.mjs:162`). De btw is `tax_amount` plus `tax2_amount` (`harvest.mjs:165`). Het open bedrag staat alleen bij status `open`, anders 0 (`harvest.mjs:165`). De betaaldatum alleen bij status `paid`, uit `paid_date` of de datum van `paid_at` (`harvest.mjs:164`). Het nummer is `number`, anders het id (`harvest.mjs:163`). De referentie is `purchase_order` (`harvest.mjs:166`). Per regel: soort, omschrijving, aantal, prijs, bedrag en of er btw op zit (`harvest.mjs:167`). De klant wordt gezocht op `harvest_id`, of de klant waarin hij is samengevoegd (`harvest.mjs:181`). Bij een bestaand `harvest_id` worden alle velden overschreven, ook `ruw`; `bijgewerkt` gaat naar nu (`harvest.mjs:182-184`). De kolommen `portaal_betaald_*` schrijft de import niet (`harvest.mjs:180`, `migraties/1375-harvest-betaald-portaal.sql:1-4`). Een factuur die in Harvest gewist wordt, blijft staan (`harvest.mjs:175`). Elke factuur is een losse opdracht aan de database, zonder transactie eromheen (`harvest.mjs:178-187`). De uitkomst is het aantal facturen en het hoogste numerieke nummer (`harvest.mjs:188`).
- **Gegevens:** schrijft `harvest_factuur`; leest `klant`.
- **Toets:** `factuurRij` in `toets.mjs:138-143`; `importeerFacturen` zelf: geen toets gevonden (niet geïmporteerd in `toets.mjs:23`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importeerFacturen`, `factuurRij` | `harvest.mjs:174`, `harvest.mjs:161` |
| De tabel | `migraties/1317-harvest-facturen.sql:7`, `migraties/1318-harvest-factuur-ruw.sql:3`, `migraties/1375-harvest-betaald-portaal.sql:4` |
