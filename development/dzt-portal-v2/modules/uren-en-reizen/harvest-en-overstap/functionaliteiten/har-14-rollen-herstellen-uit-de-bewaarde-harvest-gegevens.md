# HAR-14 Rollen herstellen uit de bewaarde Harvest-gegevens

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eenmalige migratie die de rol van elk account met Harvest-gegevens opnieuw berekent uit de bewaarde kopie, met dezelfde regels als `rolUitHarvest`.
- **Stand in v1:** eenmalig; een migratie draait één keer (`migraties/008-rollen-uit-harvest.sql`).
- **Wie:** de migratie (eigenaar van de database).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `migraties/008-rollen-uit-harvest.sql:4-9`.
- **Regels:** volgens het commentaar las de eerdere import `access_role`, dat in Harvest v2 niet bestaat, waardoor niemand admin of manager werd en elk extern adres finance kreeg (`migraties/008-rollen-uit-harvest.sql:1-3`). Alleen accounts met `harvest` (`migraties/008-rollen-uit-harvest.sql:9`). Het label `Finance` geeft `finance`; `administrator` geeft `admin`; `manager` geeft `manager`; de rest `medewerker` (`migraties/008-rollen-uit-harvest.sql:4-8`). Eén regel in `audit_event` met actie `migratie.rollen` (`migraties/008-rollen-uit-harvest.sql:11-12`).
- **Gegevens:** schrijft `gebruiker`, `audit_event`.
- **Toets:** `toets.mjs:147-153` (008 geeft dezelfde rollen als `rolUitHarvest`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De migratie | `migraties/008-rollen-uit-harvest.sql:4` |
| De regels in de code | `harvest.mjs:48` |
