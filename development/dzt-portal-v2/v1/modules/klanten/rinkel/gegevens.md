# Rinkel: gegevens

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `rinkel_sleutel` | `id`, `label` (1-40 tekens), `hash` (SHA-256 van de sleutel, 32 bytes, uniek), `actief` | `migraties/1082-rinkel.sql:4-8` | Gelezen door `rinkel/routes.mjs:26` en `scripts/rinkel.mjs:28`; geschreven door `scripts/rinkel.mjs:20`, `scripts/rinkel.mjs:25` |
| `rinkel_gesprek` | `id` (het id van Rinkel), `klant_id`, `contact` (hooguit 200 tekens), `gemaakt` | `migraties/1082-rinkel.sql:11-15` | Geschreven door `rinkel/routes.mjs:42`, `rinkel/routes.mjs:46`; gelezen door `rinkel/routes.mjs:33`, `scripts/rinkel.mjs:29` |
| `inbox` | Eén regel per persoon per gebeurtenis; deze module schrijft de soort `beller` | `migraties/1080-inbox.sql:5-17`; de soort `beller` in `migraties/1082-rinkel.sql:17-18`, later ook in `migraties/1105-inbox-breed.sql:7` | Geschreven via `inbox_meld` in `rinkel/routes.mjs:37`; gelezen door `scripts/rinkel.mjs:30` |
| `klant` | De klantnaam voor de titel | `migraties/001-basis.sql` (volgens [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md)) | Gelezen door `rinkel/routes.mjs:33` |
| `gebruiker` | Wie opnam, op e-mailadres | `migraties/001-basis.sql` (volgens de inventaris) | Gelezen door `rinkel/routes.mjs:35` |
| `externe_ref` | De koppeling Notion-klant naar DZT-klant | `migraties/006-koppelingen-en-flags.sql` (volgens de inventaris) | Gelezen door `rinkel/routes.mjs:43` |

Daarnaast leest de module de klantdata via `klantData` (Notion of, met `crm.postgres`, `crm_pagina`); zie [koppelingen](koppelingen.md).

## Eenheden en vaste afspraken

- Een telefoonnummer is in de vergelijking een reeks van 8 tot en met 15 cijfers, internationaal zonder `+` (`rinkel/kern.mjs:5-10`). Er
  wordt geen nummer opgeslagen (`migraties/1082-rinkel.sql:3`, `migraties/1082-rinkel.sql:11-15`).
- Het id van een gesprek: 1 tot 64 tekens uit `A-Z`, `a-z`, `0-9`, `_` en `-`, zowel in de code als in de database
  (`rinkel/routes.mjs:30`, `migraties/1082-rinkel.sql:12`).
- De sleutel zelf staat nergens; alleen de SHA-256 (`scripts/rinkel.mjs:20`, `scripts/rinkel.mjs:23`).
- Tijden zijn `timestamptz` met `now()` (`migraties/1082-rinkel.sql:15`); het veld `datetime` van Rinkel wordt niet gebruikt
  (`rinkel/routes.mjs:29-48`).
