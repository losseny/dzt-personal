# Mail naar werk: regels en grenzen

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Nooit versturen of een status zetten**

- De mailronde stuurt geen mail, maakt geen to-do en zet geen status; hij wijzigt, sluit of heropent geen bestaande taak (`mail/mailronde.mjs:12`, `mail/mailronde.mjs:14`). In de code van de ronde staat alleen een INSERT op `projectstap` (`mail/mailronde.mjs:163-165`).
- De koppelregel stuurt niets naar buiten en verandert geen status (`mail/koppelregel.mjs:4`). Hij koppelt nooit over een bestaande koppeling of een Ongedaan heen (`mail/koppelregel.mjs:126-127`, `mail/koppelregel.mjs:150-151`).
- Projectlog en Werk project bij zetten nooit een status (`mail/projectlog-regel.mjs:3`, `mail/projectvoorstel.mjs:3`).
- De afsluiting maakt concepten, nooit verzonden; pas de klik van de eigenaar zet ze in Gmail (`mail/notion-todo.mjs:204-205`). Voor de offertewijziging geldt hetzelfde; die regel staat sinds 21 december 2026 bij mail-weging-en-concepten. Een concept in Gmail gooit het systeem nooit weg (`mail/notion-todo.mjs:406`).
- Een potlood of werkblok heeft geen genodigden (`mail/notion-todo.mjs:45`, `mail/planblok.mjs:4-5`). DZT Mail zet een verzet blok niet terug (`mail/planblok.mjs:169`).

**Schaduw eerst**

- Alle automaten van deze module beginnen in de schaduw: de mailronde, de koppelregel, het projectlog, de bijlagen en het werkblok (zie [flags en instellingen](flags-en-instellingen.md)). De offertewijziging begint ook in de schaduw; die hoort sinds 21 december 2026 bij mail-weging-en-concepten. In de schaduw leggen ze alleen vast in hun eigen tabel of in `mail_actie`.

**Privacy**

- Privé of spam doet nooit mee: de weging, `lijktPrive` op het onderwerp en een gesprek zonder weging telt bij de mailronde als privé (`mail/mailronde.mjs:126`, `mail/koppelregel.mjs:139`, `mail/projectlog-regel.mjs:30`, `mail/projectlog-regel.mjs:39`, `mail/projectbijlage.mjs:33`, `mail/projectbijlage.mjs:51`, `mail/projectvoorstel.mjs:43`, `mail/planblok.mjs:201`, `mail/planblok.mjs:337`).
- Alleen gewone mailboxen (soort `gewoon`) in mailronde, koppelregel, projectlog en bijlagen (`mail/mailronde.mjs:122`, `mail/koppelregel.mjs:123`, `mail/projectlog-regel.mjs:29`, `mail/projectbijlage.mjs:32`).
- Regels in het projectlog uit de mail zijn alleen voor de eigenaar zichtbaar (`mail/projectlog-regel.mjs:55`, `mail/projectvoorstel.mjs:84`).
- Het model krijgt geen gereedschap; mailtekst staat tussen tags die de mail niet kan nabootsen (`mail/mailronde.mjs:56`, `mail/mailronde.mjs:62`). Werk project bij krijgt platte tekst, nooit HTML (`mail/projectvoorstel.mjs:3`).
- In logs en eigen tabellen alleen ids, codes en tellingen (`mail/mailronde.mjs:14`, `mail/koppelregel.mjs:4`, `mail/projectlog-regel.mjs:5`, `mail/projectbijlage.mjs:6`, `mail/planblok.mjs:21`, `mail/notion-todo.mjs:15`).

**Idempotentie**

- Mailronde: één rij per tijdvak (`migraties/1405-mail-ronde.sql:6`); een taak per `extern_bron` en `extern_id` (`migraties/1175-projecttaak-extern.sql:12`).
- Projectlog: één regel per bron en `extern_id` (`migraties/1192-projectlog.sql:25`); één rij per bericht (`migraties/1358-mail-projectlog.sql:10`).
- Bijlage: één rij per bericht en deel (`migraties/1359-project-alias-doc-geinstalleerd.sql:25`).
- Koppelregel: één rij per gesprek (`migraties/1345-mail-koppelregel.sql:9`).
- Werkblok: één rij per gesprek (`mail/planblok.mjs:416`, `mail/planblok.mjs:519-525`); de route op zijn klik via `once` (`mail/routes.mjs:665`).
- Uitvoerder: eerst zoeken, `aanmaak_gevraagd` voor het maken, daarna teruglezen; onzeker = nooit opnieuw maken (`mail/notion-todo.mjs:6-14`).

**Sloten en vergrendeling**

- Elke taak uit de mailronde in een eigen transactie met het project vergrendeld (`mail/mailronde.mjs:157-160`).
- Verplaatsen vergrendelt de taak en beide projecten en controleert `row_version` (`mail/mailronde.mjs:257-260`).
- Een werkblok wordt vlak voor het zetten geclaimd; elke overgang alleen vanaf `gepland` (`mail/planblok.mjs:317-322`).
- Bijlagen alleen in de eigen map in Drive (`mail/projectbijlage.mjs:4`).

**Audit**

| Actie | Wanneer | Vindplaats |
|---|---|---|
| `mailronde.taak` | De ronde schreef een taak (zonder actor) | `mail/mailronde.mjs:168` |
| `mailronde.verplaats` | De eigenaar verplaatste een taak | `mail/mailronde.mjs:267` |
| `projectlog.ongedaan` | Een mailregel ongedaan (in de route van het projectlog) | `werk/projectlog.mjs:70` |

De koppelregel, het projectlog, de bijlagen, het werkblok en de uitvoerder schrijven geen audit in de gelezen code.

Verhuisd op 21 december 2026: de regels over de offertewijziging (concepten nooit verzonden, tags in de prompt, de eindklant niet aan de leverancier, één actie per klantbericht) staan sinds het besluit van Losseny van 21 december 2026 in de [regels van mail-weging-en-concepten](../mail-weging-en-concepten/regels-en-grenzen.md), bij `mail/offertewijziging.mjs` (MLW-47 tot en met MLW-49).
