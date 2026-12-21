# Mail-kern: open vragen en niet onderzocht

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Welke vlaggen staan in productie aan: `mail.gmail`, `mail.archief`, `mail.gelezen`, `mail.filter`, `mail.werklijst`, `mail.linear`, `mail.klaar_todo`, `cc.push.vraag`?
2. Welke mailboxen zijn verbonden, met welke bundel en is er een supportmailbox?
3. Is het de bedoeling dat een mailbox gedeeld wordt (rol `reader`)? Er is geen route die een grant voor een ander maakt (knelpunt 11).
4. Is de HTML-route (MLK-15) voor een scherm dat nog moet komen?
5. Zijn `GET /api/v1/work-items`, `POST /api/v1/work-items/:id/done` en `POST /api/v1/attachments` nog nodig (knelpunt 8)?
6. Geldt na de overstap de weg via tickets uit Service (`portaalLeest`) of nog de Linear-weg (MLK-30)?
7. Wie krijgt `command` in de schil en daarmee de teller bij Mail (`dzt-schil.js:707`)?
8. Geldt migratie 018 nog: `mail.gebruiken` voor elke rol (`migraties/018-toegang-per-persoon.sql:12`)? De inventaris van rechten toont het alleen bij techlead.
9. Is het tekstherstel (MLK-55) in productie gedraaid met `--echt` of met `--bijlagen`? Is het akkoord voor `--bijlagen` gegeven (`scripts/mail-tekstherstel.mjs:8-9`)?

## Buiten de code

- De stand in productie (tellingen, foutcodes in `gmail_sync_state`, quarantaine).
- Het Command Center (`ketting-cc`) met de bron van `cc-dagzin.js`, `cc-datum.js` en de vaste regels.

## Niet onderzocht

- `docs/mail/` (`IMPLEMENTATIESTATUS.md`, `BEHEER.md`, `werklijst-concept.md`, `werklijst-bouwopdracht.md`, `onderzoek-inbox-13okt.md`, `pakket/`). `CLAUDE.md` is alleen gelezen op regels 418-445.
- `mail/toets.mjs` regel voor regel (alleen de koppen en zoektreffers), `werklijst-toets.mjs`.
- De regels van `mail/cc-dagzin.js` na regel 217 behalve 895-1000. Het bestand hoort sinds 21 december 2026 bij mail-weging-en-concepten en is daar beschreven in MLW-46.
- De bestanden van de andere mailmodules die deze module aanroept: `mail/wachten.mjs`, `mail/planblok.mjs`, `mail/koppelregel.mjs`, `mail/projectvoorstel.mjs`, `mail/concepten.mjs`, `mail/concept-opdracht.mjs`, `mail/stapel.mjs`, `mail/verstuur.mjs`, `mail/verwijder.mjs`, `mail/naar-gmail.mjs`, `mail/notion-todo.mjs`, `mail/stil.mjs`, `mail/acties.mjs`, `mail/weging.mjs`.
- De gedeelde wachtrij van Command (`synchroniseer`, `metWachtrij`, `app.js:5082-5333`, `app.js:6373`) en de concepten in Command (`app.js:4418-5081`).
- `scripts/mail.mjs` is gelezen op regels 1-95 en 165-207, niet in de bronnen van deze module.
