# SRV-31 De audit van één object lezen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regels uit het auditlog van één object opvragen: welke actie, door wie, wanneer en met welke details.
- **Stand in v1:** aan als route; een scherm dat de route aanroept is niet gevonden (zoeken op `api/audit` in alle `.js`- en `.mjs`-bestanden geeft alleen `server.mjs` en `toets.mjs`).
- **Wie:** `audit.lezen` (finance, admin en techlead volgens `migraties/003-identiteit-en-rechten.sql:19-22` en `migraties/1560-techlead-rechten.sql:8`), anders 403 (`server.mjs:745`).
- **Schermen:** geen scherm gevonden.
- **Routes, functie of taak:** `GET /api/audit?type=<type>&id=<id>` (`server.mjs:744-750`).
- **Regels:** `type` is 1 tot 40 kleine letters of `_`; `id` is 1 tot 12 cijfers; anders 400 (`server.mjs:747`). Geeft `actie`, `details`, `tijd` en de naam van de actor, op volgorde van id (`server.mjs:748-749`).
- **Gegevens:** leest `audit_event` en `gebruiker`.
- **Toets:** `toets.mjs:357` (rechten), `toets.mjs:438`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/audit'` | `server.mjs:744` |
| Tabel `audit_event` | `migraties/004-audit-en-idempotentie.sql:3` |
