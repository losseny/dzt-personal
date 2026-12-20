# ZOE-25 Chatgesprekken en e-mail in het venster

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het venster toont naast de meldingen ook de eigen chatgesprekken en, voor wie een eigen mailbox heeft, de mail uit de bak "Gevraagd aan mij". Het is één overzicht zonder samengevoegde gegevens: elke regel opent in zijn eigen module (`inbox/inbox.js:83-91`).
- **Stand in v1:** aan. Geeft een route 404 of is er geen mailbox, dan staat dat filter er niet (`inbox/inbox.js:87`, `inbox/inbox.js:96`, `inbox/inbox.js:105`).
- **Wie:** chat: wie `GET /api/chat` mag. Mail: alleen als `/api/ik` zegt dat het account Command heeft en geen agent is en het account een mailbox met de rol `editor` heeft die geen supportmailbox is (`inbox/inbox.js:98-102`).
- **Schermen:** de filters Chat en E-mail in het venster van het belletje; in het filter Alles staat de ongelezen mail tussen de meldingen, op tijd (`inbox/inbox.js:315-319`, `inbox/inbox.js:335`).
- **Routes, functie of taak:** `haalExtra` (`inbox/inbox.js:94-108`) leest `GET /api/chat`, `GET /api/ik`, `GET /api/v1/mailboxes` en `GET /api/v1/inbox?filter=aanmij&mailboxId=…`. Die routes horen bij andere modules, zie [koppelingen](../../koppelingen.md).
- **Regels:**
  - Chat en mail worden alleen gehaald als het venster open is: bij het openen en bij elke verversing daarna (`inbox/inbox.js:78`, `inbox/inbox.js:91`).
  - Van de mailboxen telt alleen de eerste die voldoet (`inbox/inbox.js:101-103`).
  - De teller van het belletje telt alleen de meldingen; ongelezen mail staat los op het filter E-mail (`inbox/inbox.js:87-88`).
  - Een chatregel toont de naam van het gesprek of met wie het is en opent `#chat/<id>` in de schil van Service (`inbox/inbox.js:111`, `inbox/inbox.js:306-309`).
  - Een mailregel toont de afzender, de tijd, het onderwerp en het begin van de tekst; hij opent `/mail#<id>` op het portaal of lokaal en anders het volledige adres van de mail op het portaal (`inbox/inbox.js:109-110`, `inbox/inbox.js:303-305`).
  - Lege lijsten: "Nog geen gesprekken." en "Geen mail." (`inbox/inbox.js:308`, `inbox/inbox.js:313`).
  - Op het tabblad Chat van Berichten staan het mailfilter en het chatfilter niet (`inbox/inbox.js:251`).
- **Gegevens:** geen eigen opslag.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor dit bestand. Wat de vier routes teruggeven en wie ze mag aanroepen, is niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `haalExtra` | `inbox/inbox.js:94` |
| `openMail`, `openChat` | `inbox/inbox.js:110-111` |
| `mailRegel` | `inbox/inbox.js:303` |
| Filter Chat en filter E-mail | `inbox/inbox.js:306-314` |
