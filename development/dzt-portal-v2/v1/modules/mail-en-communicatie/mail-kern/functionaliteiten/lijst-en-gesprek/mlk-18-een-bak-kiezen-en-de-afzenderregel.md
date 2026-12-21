# MLK-18 Een bak kiezen en de afzenderregel

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker zet een gesprek in Todo, Todo urgent, Ter info of Spam. Die keuze is persoonlijk, gaat voor elke regel en elke AI-weging en verandert niets in Gmail. Spam, of twee keer dezelfde keuze voor dezelfde afzender, wordt een vaste afzenderregel.
- **Stand in v1:** aan (`mail/routes.mjs:714`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft op het gesprek (`mail/bakken.mjs:13-21`); er is geen controle op de rol `editor` in deze functie.
- **Schermen:** Command: de knoppen Todo, Urgent, Ter info, Spam in de lijst en het gesprek en slepen naar een map (`app.js:3419-3434`, `app.js:3489-3494`); in de werklijst Ter info en terug naar Todo (`app.js:5501`, `app.js:5615`). Offline in de wachtrij (MLK-45).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/folder` met `{ bak, urgent }` en een `Idempotency-Key` (`mail/routes.mjs:714`, `mail/routes.mjs:415-419`); `maakBakken().kies` (`mail/bakken.mjs:27-58`).
- **Regels:** alleen `todo`, `info` of `spam`; urgent alleen bij Todo (`mail/bakken.mjs:11`, `mail/bakken.mjs:28-29`). De keuze krijgt bron `mens` en wist een eerdere Klaar (`mail/bakken.mjs:35-37`). Elke keuze komt in `mail_bak_correcties` (`mail/bakken.mjs:38-39`). Een afzender van het eigen domein krijgt nooit een regel (`mail/bakken.mjs:41-42`). Een andere keuze dan de bestaande regel haalt de regel weg (`mail/bakken.mjs:43`). Alleen de laatste keuze per gesprek telt mee voor "twee keer" (`mail/bakken.mjs:44-47`). Spam of twee keer dezelfde: regel met bron `spam_klik` of `herhaald` (`mail/bakken.mjs:48-53`). Idempotent per sleutel (`mail/bakken.mjs:32`, `mail/domain.mjs:39-52`). Het scherm meldt een nieuwe afzenderregel (`app.js:3413`).
- **Gegevens:** schrijft `mail_bak`, `mail_bak_correcties`, `mail_afzender_regels`, `operations`; leest `mail_threads`, `mail_messages`, `mailboxes`, `mailbox_grants`.
- **Toets:** `mail/toets.mjs:565` (bakken en Klaar).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakBakken`, `kies`, `once` | `mail/bakken.mjs:25`, `mail/bakken.mjs:27`, `mail/domain.mjs:39` |
| `bakActie`, `bakKnoppen` | `app.js:3390`, `app.js:3419` |
