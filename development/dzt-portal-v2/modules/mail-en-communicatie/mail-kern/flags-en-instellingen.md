# Mail-kern: flags en instellingen

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `mail.gmail` | Elk verkeer naar Google voor DZT Mail: verbinden, sync, labels, vangnet, archief, gelezen | false | `migraties/105-mail-v1.sql:52`, `mail/routes.mjs:454-457`, `mail/gmail/index.mjs:34`, `server.mjs:1846-1847` |
| `mail.archief` | Klaar archiveert ook in Gmail | false | `migraties/115-mail-archiveren.sql:19`, `mail/routes.mjs:428` |
| `mail.gelezen` | Een gesprek openen haalt UNREAD eraf in Gmail (eigenaar) | false | `migraties/1354-mail-gelezen.sql:4`, `mail/routes.mjs:402` |
| `mail.filter` | De lijst toont de bak van het mailfilter | false | `migraties/1360-mail-filter.sql:12`, `mail/routes.mjs:276` |
| `mail.werklijst` | De werklijst als standaardscherm onder `#mail` | false | `migraties/122-mail-werkitem.sql:24`, `mail/routes.mjs:657`, `app.js:6167` |
| `mail.linear` | Een Linear-issue koppelen (de weg voor de overstap) | false | `migraties/107-mail-werk-en-uren.sql:38`, `mail/werk.mjs:144` |
| `mail.klaar_todo` | Klaar zet de todo's op dit gesprek op Done (eigenaar) | false | `migraties/303-mail-sync.sql:5`, `server.mjs:463` |
| `cc.push.vraag` | Teruggegeven als `enabled` bij de pushinstellingen; het versturen hoort bij een andere module | false | `migraties/117-push-vraag.sql:24`, `mail/routes.mjs:636` |
| `mail.afzender`, `mail.afzender.live` | Alleen getoond in de regeltabel (meting afzendergeheugen) | true, false (inventaris) | `mail/regeltabel.mjs:99-100` |

Een vlag wordt bij elk gebruik vers gelezen (`mail/routes.mjs:455`, `scripts/mail.mjs:12`). Zetten gaat met `npm run mail -- aan|uit <schakelaar>` (`scripts/mail.mjs:170-177`). Het beheerscript van MLK-55 leest `mail.gmail` ook zelf en stopt als hij uit staat (`scripts/mail-tekstherstel.mjs:80-81`).

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Pagina van de lijst en van een folder | 50 | `mail/routes.mjs:46` |
| Berichten per gesprek, tekens per bericht, tekens totaal | 50, 20 000, 100 000 | `mail/routes.mjs:343`, `mail/routes.mjs:353-354` |
| Geldigheid leesbewijs; opruimen na | 15 minuten; 1 uur na verlopen | `mail/routes.mjs:366-368` |
| Archiveren of gelezen per keer | 100 berichten | `mail/routes.mjs:437-438`, `mail/routes.mjs:407`, `mail/gmail/client.mjs:115` |
| OAuth-cookie; OAuth-state | 600 s; 10 minuten | `mail/routes.mjs:604`, `mail/gmail/index.mjs:55` |
| Sync per ronde | 5 mailboxen, 4 pagina's, 200 berichten, 25 000 ms | `mail/gmail-dienst.mjs:53`, `mail/gmail-dienst.mjs:60`, `mail/gmail/index.mjs:275` |
| Grenzen van `sync` | 1 tot 20 pagina's, 1 tot 1000 berichten, 100 tot 55 000 ms | `mail/gmail/index.mjs:277-278` |
| Lease per mailbox | 60 000 ms | `mail/gmail/index.mjs:32`, `mail/gmail/index.mjs:280` |
| Volgende sync | 5 s, 15 s of 30 s; na een fout 30 s tot 30 min, of 60 min | `mail/gmail-dienst.mjs:44-47`, `mail/gmail-dienst.mjs:62`, `mail/gmail-dienst.mjs:70` |
| Timeout naar Google | 15 000 ms (100 tot 20 000 toegestaan) | `mail/gmail/client.mjs:41-42` |
| Eerste import | 60 dagen (`fullSyncDays`) | `mail/gmail-dienst.mjs:28` |
| Aanvullen | Verzonden 2 dagen (of `aanvul_sent_dagen`), een eigen label 365 dagen | `mail/gmail/index.mjs:310` |
| Gekozen folders | hooguit 50 | `mail/gmail/index.mjs:414` |
| Tekst per bericht bij de sync; HTML | 100 000 tekens; 524 288 tekens | `mail/gmail/normalize.mjs:123-135`, `mail/gmail/normalize.mjs:117` |
| Bijlagen als metadata | hooguit 20 | `mail/gmail/normalize.mjs:80` |
| Tekstherstel (MLK-55): welke berichten | `body_plain` korter dan 200 tekens; met `--bijlagen` reismails van de laatste 180 dagen | `scripts/mail-tekstherstel.mjs:20`, `scripts/mail-tekstherstel.mjs:27` |
| Tekstherstel (MLK-55): tempo en wachten | 1000 ms tussen berichten; bij een tijdelijke fout minstens 60 000 ms, hooguit drie keer; tussenstand elke 25 berichten | `scripts/mail-tekstherstel.mjs:33`, `scripts/mail-tekstherstel.mjs:47-49`, `scripts/mail-tekstherstel.mjs:64` |
| Vaste regels en mailfilter per aanroep | 500 gesprekken | `server.mjs:1853`, `mail/filter.mjs:30` |
| Werklijst terugkijken | 14 dagen (`NOG_DAGEN`) | `mail/werklijst.mjs:34` |
| Achter op Gmail vanaf | 3 minuten (`ACHTER_NA_MIN`) | `mail/werklijst.mjs:32` |
| Vangnet en Gmail-concepten in het geheugen | 60 000 ms | `mail/werklijst.mjs:126`, `mail/werklijst.mjs:503` |
| Contact voor relaties | 90 dagen; zoeken hooguit 30 | `mail/werklijst.mjs:385`, `mail/werklijst.mjs:409` |
| Koppeling voor Claude | zoeken 25; lezen 20 berichten, 8 000 en 30 000 tekens | `mail/routes.mjs:509`, `mail/routes.mjs:521-524` |
| Projectmail en klantmail | 100 gesprekken | `mail/routes.mjs:485` |
| Instructie bij AI-concept | 2000 tekens | `mail/routes.mjs:723` |
| Body van een verzoek | 64 KB; onder `/api/v1/drafts` 1 153 434 bytes | `server.mjs:1611` |
| Conceptlijst van Gmail in het geheugen | 20 000 ms (`CONCEPT_MS`) | `gmail.mjs:122` |
| Handtekening uit Gmail | hooguit 20 000 tekens HTML, 5000 tekens tekst | `gmail.mjs:54-55` |
| Losse venster ververst | elke 15 000 ms | `mailclient/scherm.js:301` |
| Teller in het menu | elke `60e3` ms | `dzt-schil.js:718` |

## Instellingen buiten de database

- De OAuth-client is het geheim `google-drive`; de sleutel voor de tokens het geheim `mail-sleutel` (`mail/gmail-dienst.mjs:31-33`, `mail/gmail-dienst.mjs:7-9`). Zonder beide is Gmail "niet ingericht" (`mail/gmail-dienst.mjs:39`).
- Het adres van de supportmailbox komt uit `config.json` (`support_mailbox`), met een standaard in de code (`mail/routes.mjs:47-48`, `server.mjs:466`).
- De Linear-leessleutel is het geheim `linear-lezen` (`server.mjs:1716`).
- De VAPID-sleutels voor push zijn het geheim `vapid` (`server.mjs:1728`, `scripts/mail.mjs:51-58`).
- Het token van de tweede Gmail-koppeling heet `uren-google-gmail-<id>` (`gmail.mjs:11`).
