# Datamodel: regels en grenzen

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de database en het mechanisme van de migraties altijd afdwingen of nooit doen, los van één groep tabellen. De lijsten per soort regel staan elk in een eigen bestand.

| Onderwerp | Bestand |
|---|---|
| Rechten van de app-rol per tabel, na alle migraties | [rechten-van-de-app-rol.md](rechten-van-de-app-rol.md) |
| Triggers: alleen toevoegen, sloten, meldingen | [triggers.md](triggers.md) |
| Functies in de database, met elke latere vervanging | [functies-in-de-database.md](functies-in-de-database.md) |
| Beveiliging per rij | [beveiliging-per-rij.md](beveiliging-per-rij.md) |
| Unieke indexen | [unieke-indexen.md](unieke-indexen.md) |
| Instellingen per transactie die de database leest | [instellingen-per-transactie.md](instellingen-per-transactie.md) |

## Regels van het mechanisme

| Regel | Vindplaats |
|---|---|
| Een migratie wordt één keer toegepast, in een eigen transactie | `db.mjs:106-116` |
| Een toegepast bestand dat is gewijzigd stopt de ronde | `db.mjs:107` |
| Twee processen migreren nooit tegelijk: een advisory lock op `hashtext('schema_migratie')` | `db.mjs:94` |
| Alleen de laatste migratie kan terug en alleen met een script | `db.mjs:71-78` |
| Een bestand met een naam buiten het patroon wordt niet toegepast en niet gemeld | `db.mjs:45` |
| Migreren gebeurt als eigenaar-rol; de app draait als app-rol | `server.mjs:1701-1707` |
| De app-rol kan `schema_migratie`, `rol_permissie` en `feature_flag` alleen lezen | `migraties/007-rechten-runtime-rol.sql:15` |
| De app-rol kan `audit_event` niet wijzigen of wissen; een trigger weigert dat ook voor de eigenaar-rol | `migraties/007-rechten-runtime-rol.sql:13`, `migraties/004-audit-en-idempotentie.sql:14-18` |
| Een statement van de app-rol duurt hooguit 120000 milliseconden | `db.mjs:29-31` |
| De uitzondering `app.import` op het slot van vergrendelde uren werkt niet voor de app-rol | `migraties/007-rechten-runtime-rol.sql:19-23` |

## Wat het mechanisme niet doet

- Het schrijft geen regel in `audit_event` bij het toepassen of terugdraaien van een migratie; alleen een rij in `schema_migratie` (`db.mjs:114`, `db.mjs:80`). Eén migratie schrijft zelf een auditregel (`migraties/008-rollen-uit-harvest.sql:11-12`).
- Het controleert niet of de rijen in `schema_migratie` nog een bestand hebben (`db.mjs:105`).
- Het controleert de volgorde niet: een nieuw bestand met een lager nummer dan het laatst toegepaste wordt gewoon toegepast (`db.mjs:105-116`).
- Het dwingt geen nummerblok af (`db.mjs:45`).
- Terugrollen van de code raakt de database niet (`uitrol.mjs:150`).

## Privacy

De privé-schema's en de tabellen van HR, Financiën en Strategie zijn alleen met naam en regels van de database beschreven; kolommen van de privé-schema's zijn niet overgenomen ([DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md)). Vulgegevens in migraties kunnen namen bevatten: zie [knelpunten](../knelpunten.md).
