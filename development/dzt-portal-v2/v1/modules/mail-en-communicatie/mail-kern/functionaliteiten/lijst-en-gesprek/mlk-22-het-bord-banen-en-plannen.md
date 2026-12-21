# MLK-22 Het bord: banen en plannen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bord met zes banen (Prio, Vandaag, Morgen, Wachten, Informatie, Te beoordelen). Een regel stelt per gesprek een baan voor; de gebruiker kan een gesprek naar een andere baan zetten of plannen voor vandaag of morgen.
- **Stand in v1:** aan (`mail/routes.mjs:697`, `mail/routes.mjs:761`). `[gecontroleerd]`.
- **Wie:** lezen met een grant; verplaatsen alleen als `editor` (`mail/mail-board.mjs:61`).
- **Schermen:** Command `#mail/bord` (`app.js:4246-4258`); de knoppen Plannen in het gesprek (`app.js:4102-4106`); Plan in… Vandaag of Morgen in de lijst (`app.js:3408-3410`, `app.js:3432-3433`).
- **Routes, functie of taak:** `GET /api/v1/board` (`mail/routes.mjs:697`, `mail/routes.mjs:325-332`); `POST /api/v1/threads/:id/route` (`mail/routes.mjs:761`); `createBoardService` met `list` en `move` (`mail/mail-board.mjs:35-73`); `proposedMailRoute`, `laneFor` (`mail/mail-board.mjs:9-34`).
- **Regels:** de voorgestelde baan volgt uit trefwoorden in onderwerp en tekst en een datum na `deadline`, `uiterlijk` of `due` (`mail/mail-board.mjs:9-26`). Een eigen keuze gaat voor: prioriteit, een geplande dag vandaag of eerder, morgen, anders de gekozen baan (`mail/mail-board.mjs:28-33`). Het bord toont hooguit 100 gesprekken met een bericht in de Inbox (`mail/mail-board.mjs:45-46`). Verplaatsen vraagt de verwachte route- en inhoudsversie; een andere versie geeft 409 (`mail/mail-board.mjs:57-63`). Vandaag en morgen worden een geplande dag in Amsterdamse tijd (`mail/mail-board.mjs:4-8`, `mail/mail-board.mjs:64-65`).
- **Gegevens:** leest en schrijft `mail_board_routes`; leest `mail_threads`, `mail_messages`, `thread_work_links`, `work_items`.
- **Toets:** `mail/toets.mjs:231` (plannen), `mail/toets.mjs:264`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `proposedMailRoute`, `laneFor`, `createBoardService`, `amsterdamDay` | `mail/mail-board.mjs:9`, `mail/mail-board.mjs:28`, `mail/mail-board.mjs:35`, `mail/mail-board.mjs:4` |
| `bordLijst`, `toonMailBord`, `BANEN` | `mail/routes.mjs:325`, `app.js:4246`, `app.js:3319` |
