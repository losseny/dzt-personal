# Datamodel: migraties 400 tot en met 499

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `401-google-login.sql` | 18 | `sessie` | `gebruiker` |  |  |  |  |  | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
