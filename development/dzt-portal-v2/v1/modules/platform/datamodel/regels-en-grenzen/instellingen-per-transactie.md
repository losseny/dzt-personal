# Datamodel: instellingen per transactie

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De database leest op een aantal plekken een instelling van de sessie (`current_setting`). De code zet die met `set_config(…, true)` of `SET LOCAL`, dus voor één transactie.

| Instelling | Wat de database ermee doet | Gelezen in | Gezet in |
|---|---|---|---|
| `app.import` | Staat hij op `aan` en doet niet de app-rol de wijziging, dan mag een vergrendeld uur veranderen | `migraties/007-rechten-runtime-rol.sql:23` | `harvest.mjs:69`; `migraties/002-geld-en-minuten.sql:3`; `migraties/009-uren-week.sql:24` |
| `dzt.ik` | Wie de wijziging deed, voor de meldingen in de inbox | `migraties/1080-inbox.sql:21` | `server.mjs:1152`; `urenmcp/mcp.mjs:138`; `webofferte/webofferte.mjs:369` |
| `dzt.offerte_wissen` | Staat hij op `ja`, dan mag een offerteversie zonder akkoord worden gewist | `migraties/1013-termijnen-en-verwijderen.sql:28` | de functie `offerte_wissen` zelf (`migraties/1013-termijnen-en-verwijderen.sql:49-51`) |
| `dzt.klok` | De lokale tijd voor de regel van de triagemelding | `migraties/1456-triage-filter.sql:10` | `inbox/toets.mjs:28` (alleen de toets, volgens `migraties/1456-triage-filter.sql:7`) |
| `learning.ik` en `learning.eigenaar` | Beveiliging per rij in het schema `learning` en op `vraag`, `feedback` en `dashboard_keuze` | `migraties/961-learning.sql:24-25` | `learning/routes.mjs:30`; `learning/stof.mjs:338`; `team/jedag.mjs:197` |
| `fit.owner_id` | Beveiliging per rij in `personal_fit` | `migraties/502-fit.sql:146` | `fit/opslag.mjs:25`; `scripts/fit.mjs:15` |
| `verbouwing.owner_id` | Beveiliging per rij in `personal_verbouwing` | `migraties/602-verbouwing.sql:51-52` | `verbouwing/routes.mjs:41` |
| `groei.owner_id` | Beveiliging per rij in `personal_groei` | `migraties/605-groei.sql:64-65` | `groei/routes.mjs:65`; `groei/leren.mjs:381`; `groei/rapport.mjs:99`; `kantoor/tips.mjs:310`; `scripts/groei.mjs:78` |

De kolom Gezet in komt uit zoeken op `set_config` en `SET LOCAL` in de `.mjs`-bestanden buiten de toetsen; of dat alle plekken zijn is `[onbekend]`. Een instelling die niet is gezet leest de database als leeg (`current_setting(…, true)`); bij beveiliging per rij ziet de sessie dan geen rijen.

Om `app.import` te kunnen gebruiken moet de schrijver een andere rol zijn dan `dzt_uren` (`migraties/007-rechten-runtime-rol.sql:19-23`; `toets.mjs:88`).
