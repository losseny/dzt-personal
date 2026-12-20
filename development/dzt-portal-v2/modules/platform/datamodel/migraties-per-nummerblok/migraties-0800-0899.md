# Datamodel: migraties 800 tot en met 899

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `801-exact.sql` | 36 | `exact_bestemming`, `exact_verzending` |  | 1 | 1 |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
