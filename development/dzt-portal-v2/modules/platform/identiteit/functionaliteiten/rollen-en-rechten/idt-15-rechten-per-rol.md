# IDT-15 Rechten per rol

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk account heeft een rol. De rol geeft een lijst permissies; een route vraagt met `mag` of de permissie er is. Ontbreekt een regel, dan is het nee.
- **Stand in v1:** aan (`server.mjs:520-524`, `hulp.mjs:11`).
- **Wie:** iedereen met een account.
- **Schermen:** geen eigen scherm; de rol is te kiezen in het scherm Accounts (IDT-23).
- **Routes, functie of taak:** geen route; `mag` (`hulp.mjs:11`), de rechtenquery in `gebruiker` (`server.mjs:520-524`).
- **Regels:** De rollen die bij een account te kiezen zijn staan in `ROLLEN`: admin, manager, medewerker, finance, stagiair, techlead, partner, marketing en kantoorscherm (`server.mjs:324`). De database kent daarnaast agent en klant (`migraties/1196-kantoorscherm.sql:6`). De permissies per rol staan in `rol_permissie`, gevuld door migraties (`migraties/003-identiteit-en-rechten.sql:7-22`); de eerste migratie zegt dat wijzigen een nieuwe migratie is (`migraties/003-identiteit-en-rechten.sql:13`). De database-rol waarmee de app draait mag `rol_permissie` niet wijzigen (`migraties/007-rechten-runtime-rol.sql:15`). De rol techlead begon met de rechten van manager (`migraties/1014-rollen-team.sql:9`). De rollen partner, marketing, klant en kantoorscherm hebben geen rijen in `rol_permissie`; voor hen bepaalt het slot per rol wat bestaat (`migraties/1160-marketing.sql:6-7`, `migraties/1189-klantportaal.sql:4`, `migraties/1196-kantoorscherm.sql:2-3`, IDT-27). De rol agent heeft vaste rechten in de code (IDT-04). De volledige tabel permissie per rol staat in [inventaris/rechten.md](../../../../../inventaris/rechten.md).
- **Gegevens:** leest `rol_permissie`, `gebruiker`.
- **Toets:** `toets.mjs:72` (FUND-08: de runtime-rol kan rechten niet wijzigen); `toets.mjs:354` (rechten per route en rol).
- **Zekerheid:** `[gecontroleerd]` voor het mechanisme. Welke rechten een rol in productie heeft is `[onbekend]`: `migraties/1560-techlead-rechten.sql:1-2` beschrijft dat rechten ook rechtstreeks in de productiedatabase zijn gezet.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mag` | `hulp.mjs:11` |
| `ROLLEN` | `server.mjs:324` |
| `rol_permissie` | `migraties/003-identiteit-en-rechten.sql:7` |
| De controle op de rol in de database | `migraties/1196-kantoorscherm.sql:5-6` |
