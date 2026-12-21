# Tweede lezer: mail-en-communicatie

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 1393 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [MLK-55 Oude berichten eenmalig tekst en bijlagen herstellen](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/mailboxen-en-gmail/mlk-55-oude-berichten-eenmalig-tekst-en-bijlagen-herstellen.md) | Stand in v1 | ontbreekt de kolom, dan stopt het met "migratie 132 ontbreekt (eerst uitrollen)" (`scripts/mail-tekstherstel.mjs:86`) | klopt | Regel 86 meldt bij foutcode 42703 (kolom bestaat niet) "migratie 132 ontbreekt (eerst uitrollen)" en zet exitcode 1. |
| 2 | [MLW-35 Verstuur: één concept versturen op de eigen klik](../../modules/mail-en-communicatie/mail-weging-en-concepten/functionaliteiten/verstuur-en-verwijder/mlw-35-verstuur.md) | Wie | Een eigen Google-toestemming van de soort `verstuur` (`mail/verstuur.mjs:41-43`, `mail/verstuur.mjs:72`) | klopt | Regel 41 tot 43 nemen het geheim van `SOORTEN.verstuur` per gebruiker; regel 72 weigert met `geen_toestemming` als dat niet gekoppeld is. |
| 3 | [MLK-55 Oude berichten eenmalig tekst en bijlagen herstellen](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/mailboxen-en-gmail/mlk-55-oude-berichten-eenmalig-tekst-en-bijlagen-herstellen.md) | Gegevens | schrijft `mail_messages` (`body_plain`, `bijlagen`) (`scripts/mail-tekstherstel.mjs:61-62`) | klopt | Regel 61 en 62 doen `UPDATE mail_messages SET body_plain ..., bijlagen ...`, alleen met `--echt`. |
| 4 | [MLK-16 Gelezen en ongelezen](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/lijst-en-gesprek/mlk-16-gelezen-en-ongelezen.md) | Schermen | Command `#gesprek/<id>`: gelezen pas als het venster zichtbaar is en het gesprek open staat (`app.js:4236-4243`) | klopt | Regel 4236 tot 4243 bevestigen gelezen alleen bij een zichtbaar venster en hash `#gesprek/<id>`, anders op `visibilitychange`. |
| 5 | [MLK-01 Toegang tot DZT Mail: de facade `/api/v1` en de mail-actor](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/toegang/mlk-01-toegang-de-facade-api-v1-en-de-mail-actor.md) | Regels | Op het portaal staat alleen `POST /api/v1/threads/:id/done` in `PORTAAL_PAD` (`server.mjs:267`). | klopt | In de regex op regel 267 is `^/api/v1/threads/<uuid>/done$` het enige `/api/v1`-pad. De regex kijkt niet naar de methode, maar de facade kent op dat pad alleen `POST` (`mail/routes.mjs:744`). |
| 6 | [MLK-43 Relaties zoeken en het relatiebeeld](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/werklijst/mlk-43-relaties-zoeken-en-het-relatiebeeld.md) | Stand in v1 | aan (`mail/routes.mjs:467-472`, `mail/routes.mjs:690`) | klopt | Regel 467 tot 472 (relatiebeeld) en 690 (`GET /relaties`) staan er zonder vlag. |
| 7 | [MLK-50 AI-concept en mailactie ongedaan in de facade](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/doorgegeven/mlk-50-ai-concept-en-mailactie-ongedaan-in-de-facade.md) | Regels | Ongedaan kent alleen de sleutels `todo`, `sales`, `factuur`, `team`, `agenda`, `afwijzing`, `factuurlabel`, `potlood`, `planblok` (`mail/routes.mjs:738`) | klopt | Regel 738 weigert met 400 `invalid_key` elke andere sleutel dan deze negen. |
| 8 | [CHT-16 Claude leest koppelbare groepen](../../modules/mail-en-communicatie/chat-en-teambord/functionaliteiten/cht-16-claude-leest-koppelbare-groepen.md) | Stand in v1 | achter de flag `chat.koppeling` (false) (`chat/routes.mjs:78`). | klopt deels | Regel 78 eist de vlag `KOPPEL_VLAG` (`chat.koppeling`, regel 15), anders 404. Dat hij false is, staat niet op regel 78 maar in `migraties/1436-chat-koppelbaar.sql:11`. |
| 9 | [CHT-17 Het scherm Chat in Werk](../../modules/mail-en-communicatie/chat-en-teambord/functionaliteiten/cht-17-het-scherm-chat-in-werk.md) | Schermen | `portaal#chat` stuurt door naar `/werk#chat` (`portaal/portaal.js:2788`) | klopt | Regel 2788 doet `location.replace` naar `/werk` met de hash `#chat` of `#chat/<id>`. |
| 10 | [MLK-36 Een actie op een werkitem](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/werklijst/mlk-36-een-actie-op-een-werkitem.md) | Regels | Akkoord of Naar team gebruikt een bestaande todo van dit gesprek, of plant er een in `mail_actie` met domein uit `TODO_DOMEIN`; Naar team krijgt als deadline de volgende maandag (`mail/werklijst.mjs:577-589`, `mail/werklijst.mjs:455`) | klopt | Regel 577 tot 589 doen dit; `team` krijgt `volgendeMaandag` als deadline (regel 588). `TODO_DOMEIN` staat op regel 455. |
| 11 | [MLK-03 De eigen mailbox aanwijzen](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/mailboxen-en-gmail/mlk-03-de-eigen-mailbox-aanwijzen.md) | Stand in v1 | aan (`mail/routes.mjs:566-595`) | klopt | Regel 566 tot 595 is `POST /mailboxes` zonder vlag. De reeks bevat ook de supportmailbox (regel 571 tot 581). |
| 12 | [MLN-12 Een mailregel of voorstelregel ongedaan maken](../../modules/mail-en-communicatie/mail-naar-werk/functionaliteiten/projectlog-en-bijlagen/mln-12-een-mailregel-ongedaan-maken.md) | Regels | alleen een regel van dit project met bron `mailregel` of `mailvoorstel` die nog niet weg is; anders 404 (`mail/projectlog-regel.mjs:69-71`, `werk/projectlog.mjs:69`) | klopt | `projectlogOngedaan` (regel 68 tot 71) werkt alleen bij dit project, bron `mailregel` of `mailvoorstel` en `weg IS NULL`; `werk/projectlog.mjs:69` geeft anders 404. |
| 13 | [MLK-01 Toegang tot DZT Mail: de facade `/api/v1` en de mail-actor](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/toegang/mlk-01-toegang-de-facade-api-v1-en-de-mail-actor.md) | Regels | Bij een 404 noemt het antwoord nooit de oorzaak: `niet gevonden` (`mail/routes.mjs:888`) | klopt deels | Regel 888 geeft `niet gevonden` alleen bij een `AppError` of `GmailError` met 404. Een onbekende route geeft `onbekend` (regel 881), regel 798 geeft `{ error: onbekend }` en Ongedaan geeft de code `niet_gevonden` (regel 741). De oorzaak noemt geen van alle, maar de tekst is niet altijd `niet gevonden`. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 11 |
| klopt deels | 2 |
| klopt niet | 0 |

De regelnummers kloppen overal. De twee afwijkingen zijn van dezelfde soort: de bewering zegt meer dan op de vindplaats staat (een vlagwaarde die in een migratie staat, een regel die voor één soort fout geldt en als "nooit" voor elke 404 is opgeschreven).
