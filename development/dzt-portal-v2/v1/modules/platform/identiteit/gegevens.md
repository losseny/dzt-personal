# Identiteit: gegevens

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `gebruiker` | Het account: `email` (uniek, kleine letters), `naam`, `rol`, `actief`, `uren_week`, `access_issuer`, `access_subject`, `google_subject` en velden van andere modules | `migraties/001-basis.sql:5-14`; `migraties/003-identiteit-en-rechten.sql:3-5`; `migraties/401-google-login.sql:4`; de toegestane rollen het laatst in `migraties/1196-kantoorscherm.sql:5-6` | geschreven door `server.mjs` (koppelen, accounts) en `google-login.mjs`; gelezen door die twee en door bijna elke andere module |
| `rol_permissie` | Per rol de permissies | `migraties/003-identiteit-en-rechten.sql:7-22`; daarna gevuld door 28 migraties (zie [inventaris/rechten.md](../../../inventaris/rechten.md)); de toegestane rollen het laatst in `migraties/1014-rollen-team.sql:7-8` | gelezen door `server.mjs:520`, `server.mjs:536`; de app kan er niet in schrijven (`migraties/007-rechten-runtime-rol.sql:15`) |
| `gebruiker_uit` | Per persoon de modules die uit staan, met wie het zette en wanneer | `migraties/018-toegang-per-persoon.sql:4-10` | `server.mjs:521`, `server.mjs:537`, `server.mjs:793-794` |
| `sessie` | De eigen sessies: SHA-256 van het cookie, account, `aangemaakt`, `laatst_gezien`, `verloopt`, `max_tot`, `ip`, `apparaat`, `adres` | `migraties/401-google-login.sql:8-18`; `adres` in `migraties/1213-klant-login.sql:23` | `google-login.mjs` (rijen met `adres IS NULL`), `server.mjs:535`, `server.mjs:783`, `server.mjs:804`, `achtergrond.mjs:272`; rijen met een adres zijn van de module klantportaal |
| `eigenaar_slot` | Een rij: `stand`, het versleutelde geheim van de code-app (`totp_geheim`, `totp_nieuw`), `totp_stap`, `webauthn_id`, `mislukt`, `slot_tot`, `gewijzigd` | `migraties/1530-eigenaar-slot.sql:8-19` | `eigenaarslot/slot.mjs`; `scripts/eigenaar-slot.mjs` |
| `eigenaar_passkey` | Per passkey het id, het algoritme, de publieke sleutel (`jwk`), de teller, een naam, `gemaakt` en `laatst` | `migraties/1530-eigenaar-slot.sql:21-29` | `eigenaarslot/slot.mjs`; `scripts/eigenaar-slot.mjs` |
| `eigenaar_herstelcode` | De SHA-256 van een herstelcode en wanneer hij gebruikt is | `migraties/1530-eigenaar-slot.sql:31-34` | `eigenaarslot/slot.mjs`; `scripts/eigenaar-slot.mjs` |
| `eigenaar_ontgrendeling` | Per toestel en adres de SHA-256 van het cookie, het adres en `verloopt` | `migraties/1530-eigenaar-slot.sql:36-42` | `eigenaarslot/slot.mjs`; `scripts/eigenaar-slot.mjs` |
| `audit_event` | De audit-acties van deze module (zie [regels en grenzen](regels-en-grenzen.md)) | `004-audit-en-idempotentie.sql` (niet gelezen; module datamodel) | via `audit` (`hulp.mjs:18`) |
| `feature_flag` | Gelezen door `GET /api/ik` voor velden van andere modules | `006-koppelingen-en-flags.sql` (niet gelezen) | `server.mjs:655-680` |

Terugdraaien van de tabellen van het tweede slot: `migraties/terug/1530-eigenaar-slot.sql` (niet gelezen; genoemd in `migraties/1530-eigenaar-slot.sql:7`).

## Eenheden en vaste afspraken

- **Hash in plaats van waarde.** Van het sessiecookie, het cookie van de ontgrendeling en een herstelcode staat alleen de SHA-256 in de database (`google-login.mjs:20`, `google-login.mjs:85`, `eigenaarslot/slot.mjs:36`, `eigenaarslot/slot.mjs:82`, `eigenaarslot/slot.mjs:90`); de database eist een lengte van 32 bytes (`migraties/401-google-login.sql:9`, `migraties/1530-eigenaar-slot.sql:32`, `migraties/1530-eigenaar-slot.sql:37`).
- **Het geheim van de code-app** staat versleuteld met de sleutel van de kluis, onder het label `eigenaar_slot` (`eigenaarslot/slot.mjs:46-47`, `server.mjs:479`).
- **E-mailadressen** staan in kleine letters (`migraties/001-basis.sql:7`, `access.mjs:55`, `server.mjs:753`, `server.mjs:765`).
- **Identiteit** is het paar `issuer` en `subject` bij Access en de `sub` bij Google; het e-mailadres dient alleen voor de eerste koppeling (`migraties/003-identiteit-en-rechten.sql:1-2`, `migraties/401-google-login.sql:2-4`).
- **Tijden** in de sessie en de ontgrendeling zijn `timestamptz`; de duur staat in de code: 30 dagen en 90 dagen voor de sessie (`google-login.mjs:84`), 12 uur voor de ontgrendeling (`eigenaarslot/slot.mjs:29`).
- **Eén rij.** `eigenaar_slot` heeft een sleutel die alleen `true` kan zijn (`migraties/1530-eigenaar-slot.sql:9`).
- **Rechten in de database.** De rol van de app (`dzt_uren`) mag de kolom `stand` van `eigenaar_slot` niet wijzigen (`migraties/1530-eigenaar-slot.sql:44-48`) en `rol_permissie` niet wijzigen (`migraties/007-rechten-runtime-rol.sql:15`).
