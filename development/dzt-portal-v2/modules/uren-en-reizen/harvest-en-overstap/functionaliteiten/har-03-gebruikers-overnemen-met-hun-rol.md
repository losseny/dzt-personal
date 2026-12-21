# HAR-03 Gebruikers overnemen met hun rol

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke Harvest-gebruiker wordt een account in het portaal, op e-mailadres, met naam, actief, contracturen per week en een rol uit Harvest.
- **Stand in v1:** aan, als deel van de import (HAR-01).
- **Wie:** de import (eigenaar van de database).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importeer` (`harvest.mjs:70-78`), `rolUitHarvest` (`harvest.mjs:48-52`).
- **Regels:** gelezen uit `/users?per_page=2000` (`harvest.mjs:56`). Het e-mailadres gaat naar kleine letters (`harvest.mjs:75`). De naam is voornaam plus achternaam (`harvest.mjs:75`). `uren_week` is `weekly_capacity` gedeeld door 3600, of leeg (`harvest.mjs:76`). Bij een bestaand e-mailadres worden naam, actief, `uren_week`, `harvest_id` en `harvest` bijgewerkt, de rol niet: die zet de import alleen de eerste keer (`harvest.mjs:71-74`). De rol: het label `Finance` in `roles` geeft `finance`; anders `administrator` in `access_roles` geeft `admin`, `manager` geeft `manager`, de rest `medewerker` (`harvest.mjs:48-52`). Een adres buiten het eigen domein krijgt geen extra rol (`harvest.mjs:46-47`). Het hele Harvest-record staat in `gebruiker.harvest` (`harvest.mjs:76`).
- **Gegevens:** schrijft `gebruiker`.
- **Toets:** `toets.mjs:137`, `toets.mjs:144-146` (rollen uit `access_roles`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rolUitHarvest`, de lus over gebruikers | `harvest.mjs:48`, `harvest.mjs:70` |
| De tabel | `migraties/001-basis.sql:5-14` |
