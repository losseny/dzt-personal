# Rinkel: flags en instellingen

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

De module heeft geen eigen flag: in `rinkel/` en in `server.mjs:1445-1452` wordt geen flag gelezen. Indirect telt `crm.postgres` (beginwaarde
`false`, `migraties/1216-crm.sql:21`): die bepaalt of de klantdata uit Notion of uit PostgreSQL komt (`klanten/routes.mjs:70`). Die flag hoort
bij de module van `klanten/`.

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Afzenderadressen | twee vaste adressen in `RINKEL_IPS` (niet overgenomen); volgens het commentaar uit de documentatie van Rinkel van 3 november 2026 | `rinkel/routes.mjs:13` |
| Lengte van de sleutel in het pad | 43 tekens | `rinkel/routes.mjs:14` |
| Grootte van de body | 4096 bytes | `server.mjs:1448` |
| Id van een gesprek | 1 tot 64 tekens | `rinkel/routes.mjs:30`, `migraties/1082-rinkel.sql:12` |
| `answeredBy` | afgekapt op 200 tekens | `rinkel/routes.mjs:35` |
| Contactnaam | afgekapt op 200 tekens | `rinkel/routes.mjs:46`, `migraties/1082-rinkel.sql:14` |
| Titel van de inboxregel | afgekapt op 300 tekens | `migraties/1080-inbox.sql:27` |
| Bewaartermijn gesprek | 1 dag | `rinkel/routes.mjs:42` |
| Lengte telefoonnummer | 8 tot en met 15 cijfers | `rinkel/kern.mjs:10` |
| Landnummer bij een nummer met één `0` vooraan | `31` | `rinkel/kern.mjs:9` |
| Wie een regel kan krijgen | actief, rol niet `agent` of `kantoorscherm`, e-mail op het domein van DZT | `rinkel/routes.mjs:15` |
| Label van een sleutel | 1 tot en met 40 tekens | `scripts/rinkel.mjs:12`, `migraties/1082-rinkel.sql:6` |
| Host in het webhookadres | vast in het script, gelijk aan `PUBLIEK` | `scripts/rinkel.mjs:8`, `server.mjs:226` |
| Ouderdom van de klantdata | hooguit 10 minuten voor een nieuwe lezing start; eerste lezing hooguit 7 seconden wachten | `klanten/routes.mjs:35` |

Op het toestel bewaart de module niets: ze heeft geen scherm.
