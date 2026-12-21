# Mail-kern: verschillen tussen documentatie en code

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:422`: **alleen lezen (`gmail.readonly`)**; ook `migraties/105-mail-v1.sql:2-3` | Er zijn drie bundels: `lezen`, `archief` met `gmail.modify` en `support` met `gmail.compose` (`mail/gmail/client.mjs:2-7`). Met `archief` haalt de code INBOX en UNREAD van berichten af en zet een factuurlabel (`mail/gmail/index.mjs:434-513`); met `support` maakt hij concepten (`mail/gmail/index.mjs:586-592`) |
| `CLAUDE.md:427` en `mail/routes.mjs:7`: aanwijzen kan in v1 alleen het eigen adres | Ook de supportmailbox kan worden aangewezen, met het adres uit de configuratie (`mail/routes.mjs:571-582`) |
| Commentaar `mail/routes.mjs:568`: de supportmailbox is nooit werk in DZT Mail via row level security, migratie 1125 | Row level security is geprobeerd en verlaten; de uitsluiting staat in de sync (`migraties/1126-support-alleen-inname.sql:5-9`, `mail/gmail/index.mjs:185-204`) |
| Commentaar `mail/gmail-dienst.mjs:2`: de sync-ronde draait elke halve minuut; `mail/werklijst.mjs:5`: de sync loopt elke 30 s; `mailclient/scherm.js:300`: de sync elke 30 s | De taak `mail-sync` draait elke 15 000 ms, 's nachts hooguit elke minuut (`server.mjs:1840-1845`) |
| Commentaar `mailclient/scherm.js:300`: de lijst kijkt elke minuut stil mee | De lijst kijkt elke 15 000 ms (`mailclient/scherm.js:301`) |
| Commentaar `mail/routes.mjs:530-531`: de HTML voor de weergave in een afgesloten kader, opgeschoond met DOMPurify in de browser | Geen scherm in de repo roept de route aan en DOMPurify komt nergens voor (zoekopdracht; MLK-15) |
| Commentaar `mail/bakken.mjs:6`: Klaar … Gmail verandert nergens | Met `mail.archief` aan archiveert Klaar in Gmail (`mail/routes.mjs:746`, `mail/routes.mjs:427-452`); het scherm zegt dat ook (`app.js:3501`) |
| `CLAUDE.md:429`: OAuth-client = die van Drive (Desktop, loopback) | Komt overeen (`mail/gmail-dienst.mjs:31-32`, `mail/gmail-dienst.mjs:25`) |
| Commentaar `dzt-schil.js:703`: de teller alleen voor de eigenaar | De code toont hem bij `command` (`dzt-schil.js:707`, `dzt-schil.js:718`); wie `command` is, is in deze module niet nagegaan `[onbekend]` |

Niet als verschil gevonden in de gelezen secties: de rechten per mailbox (`CLAUDE.md:427`), de schakelaar `mail.gmail` (`CLAUDE.md:428`), de handtekening uit Gmail (`CLAUDE.md:424-426`) en de volgorde van het mailfilter (`mail/filter.mjs:4-5`) komen overeen met de code. `docs/mail/` is niet gelezen.
