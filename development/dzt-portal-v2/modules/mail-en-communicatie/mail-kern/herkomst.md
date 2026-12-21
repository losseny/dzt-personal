# Mail-kern: herkomst

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De bron is een commentaar in de code, een migratie of `CLAUDE.md`. Een citaat staat er alleen als het zo in de bron staat.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | Dennie | besluit | DZT Mail als module in DZT Uren, alleen concepten en nooit versturen, `gmail.readonly`, eerste proef op zijn eigen adres | `migraties/105-mail-v1.sql:2-3`; `CLAUDE.md:418-430` ("DZT Mail (13 okt 2026)") |
| 13 oktober 2026 | Dennie | besluit | Folders: ongelezen Todo in Nieuw binnen, gelezen Todo in Todo, Klaar apart | `mail/routes.mjs:49-50` |
| 13 oktober 2026 | Dennie | besluit | Bakken (Todo met urgent, Ter info, Spam) en Klaar per gebruiker | `mail/bakken.mjs:2` |
| 13 oktober 2026 | Dennie | besluit | Archiveren in Gmail na Klaar of Heropen, met een eigen toestemming | `mail/routes.mjs:421-422`, `mail/gmail/client.mjs:3` |
| 13 oktober 2026 | Dennie | besluit | De weging verhuist uit het Command Center; de vaste regels worden letterlijk overgenomen | `mail/regels.mjs:2-4` |
| 13 oktober 2026 | Dennie | gezegd | Gmail voor offertes: *"ja bouw het zo met attachment"* | `gmail.mjs:2` |
| 13 oktober 2026 | `[onbekend]` | regel | Eigen nummerblok voor mailmigraties vanaf 101 | `CLAUDE.md:430` |
| 14 oktober 2026 | Dennie | gezegd | *"verzonden van 48 uur is genoeg"* | `mail/gmail/index.mjs:308` |
| 14 oktober 2026 | Dennie | besluit | Gevraagd aan jou: schreef hij daarna zelf, dan staat het onder Je wacht op ("Mail én bureau") | `mail/routes.mjs:57-59` |
| 14-15 oktober 2026 | Dennie | gezegd | De werklijst: *"een dubbele check dat er geen vragen of mails doorheen vallen. Anders blijf je checken of blijf je Gmail checken."* | `mail/werklijst.mjs:2-4` |
| 15 oktober 2026 | Dennie | gezegd | Een antwoord dat hij in Gmail schreef, moet DZT Mail zien: dan staat het gesprek onder Je wacht op (het citaat noemt een naam, niet overgenomen) | `mail/routes.mjs:52-53` |
| 15 oktober 2026 | Dennie | besluit | Ontwerp W1 voor de werklijst: *"ik kies W1, bouw de werklijst en maak natuurlijk de rest werkende"* | `app.js:5378`, `mailweergave.js:180` |
| 15 oktober 2026 | Dennie | besluit | Het laatste werkitem afronden telt als Klaar, ook voor de todo: *"Ja, ook bij afronden"* | `mail/routes.mjs:674-675` |
| 15 oktober 2026 | Dennie | gezegd | Nog niet beoordeeld in tweeën: *"Ingeklapt tonen"* | `mailweergave.js:530` |
| 16 oktober 2026 | Dennie | gezegd | Verzonden: *"Eenmalig 60 dagen maar doe die sync dan dinsdag even"* | `mail/verzonden.mjs:2`, `mail/gmail/index.mjs:309` |
| 21 oktober 2026 | `[onbekend]` | regel | Eenmalig tekstherstel van berichten van vóór de HTML-fix; nooit iets in Gmail wijzigen; in het log alleen tellingen en codes | `scripts/mail-tekstherstel.mjs:1-4`, `scripts/mail-tekstherstel.mjs:13`; `CLAUDE.md:1175-1179` |
| 22 oktober 2026 | `[onbekend]` (review) | regel | Tekstherstel: afgekapte berichten niet opnieuw ophalen; een vaste fout bij één bericht tellen en doorgaan; de lezer zonder actor niet op het object van de server | `scripts/mail-tekstherstel.mjs:17`, `scripts/mail-tekstherstel.mjs:44-45`, `mail/gmail/index.mjs:533-534` |
| 22 oktober 2026 | `[onbekend]` (review) | regel | Tekstherstel met `--bijlagen` pas na een ja van Dennie | `scripts/mail-tekstherstel.mjs:8-9`; `CLAUDE.md:1180` |
| 23 oktober 2026 | Dennie | gezegd | De handtekening uit Gmail onder al zijn concepten, *"de klassieke"* | `gmail.mjs:43-44` |
| 23 oktober 2026 | Dennie | gezegd | Het Gmail-concept bij een gesprek: *"ja zeker naar gmail"* | `mail/routes.mjs:802` |
| 23 oktober 2026 | `[onbekend]` (root-`CLAUDE.md`) | regel | Versturen alleen op de klik van de eigenaar, met de knop Verstuur | `mail/routes.mjs:8-9`, `gmail.mjs:6` |
| 29 oktober 2026 | Dennie | besluit | De regeltabel: *"Go for it"* | `mail/regeltabel.mjs:2` |
| 4 november 2026 | Dennie | besluit | De supportmailbox: het adres voor klanten blijft een Google-groep; een Workspace-gebruiker is lid en DZT leest die mailbox | `migraties/1125-support-mailbox.sql:1-4` |
| 4 november 2026 | `[onbekend]` | waarneming | Row level security op `mail_threads` en `mail_messages` werkte, maar kostte elke zoekopdracht een volle scan; de uitsluiting staat daarom in de sync | `migraties/1126-support-alleen-inname.sql:5-9` |
| 26 november 2026 | Dennie | besluit | Monitoringmails uit de werklijst: *"Ja, haal ze eruit"* (schermreview B3) | `mail/werklijst.mjs:339-340` |
| 3 december 2026 | Dennie | gezegd | Het losse venster: *"begin maar met een losse client voor op windows ... die mail kan ontvangen en versturen"* | `mailclient/scherm.js:1` |
| 3 december 2026 | Dennie | besluit | M4: een gesprek openen haalt UNREAD eraf in Gmail | `mail/routes.mjs:395-397` |
| 4 december 2026 | Dennie | gezegd | Het mailfilter: *"een flinke filter in dzt mail ... voor alles wat spam is of reclame versus alles wat ik meelees versus als er wat gevraagd word aan mij. doe dat met een if this then that regel"* | `mail/filter.mjs:1-3` |
| 4 december 2026 | Dennie | gezegd | De teller: *"bij dzt mail in het menu wel zien als er nieuwe berichten zijn"* | `dzt-schil.js:703` |
| 4 december 2026 | Dennie | gezegd | *"zet antwoord klaar met AI (op basis van alle kennis die je hebt) en speech to text"* | `mailclient/scherm.js:146` |
| 4 december 2026 | `[onbekend]` | regel | De sync elke 15 s (was 30 s) | `server.mjs:1840` |
| 19 december 2026 | `[onbekend]` ("keuze 15, volgens advies") | besluit | Projectmail en klantmail alleen voor het adres van de eigenaar, niet voor elke admin met `cc.eigenaar` | `mail/routes.mjs:474` |
| 20 december 2026 | `[onbekend]` (verbeterpunt 33) | regel | De sync 's nachts hooguit elke minuut | `server.mjs:1841` |
| 20 december 2026 | `[onbekend]` (verbeterpunt 18) | regel | Het agent-account nooit naar een adres dat het systeem nooit zag | `mail/routes.mjs:862` |

De stand en besluiten van DZT Mail staan volgens `CLAUDE.md:421` in `docs/mail/IMPLEMENTATIESTATUS.md`; dat bestand is niet gelezen (zie [open-vragen](open-vragen.md)).
