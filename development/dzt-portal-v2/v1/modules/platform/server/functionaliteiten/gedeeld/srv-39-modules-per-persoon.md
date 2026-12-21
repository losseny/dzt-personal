# SRV-39 Modules die per persoon uit kunnen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van modules die een beheerder per persoon kan uitzetten en de rekenregel die daar de rechten van afleidt.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; gebruikt door SRV-10, SRV-29 en SRV-32.
- **Schermen:** Command, Instellingen › Accounts & bedrijf (`app.js:2942`).
- **Routes, functie of taak:** `MODULES`, `rechtenNa`, `modulesVan` (`hulp.mjs:40-61`).
- **Regels:**
  - Elf modules, elk met een naam en de voorvoegsels van de rechten die erbij horen: `mail`, `uren`, `ritten`, `offertes`, `facturen`, `geld`, `tarieven`, `notities`, `cc`, `werk`, `sales` (`hulp.mjs:44-57`).
  - Staat een module uit, dan vallen alle rechten met die voorvoegsels weg (`hulp.mjs:59`). Aanzetten boven de rol kan niet: de regel haalt alleen weg.
  - Beheer staat er niet tussen (`hulp.mjs:42`).
  - `modulesVan` geeft de modules waarvan de rol minstens één recht heeft (`hulp.mjs:61`).
- **Gegevens:** `gebruiker_uit` (gelezen en geschreven in `server.mjs`).
- **Toets:** `toets.mjs:2185`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MODULES` | `hulp.mjs:44` |
| `rechtenNa`, `modulesVan` | `hulp.mjs:59`, `hulp.mjs:61` |
