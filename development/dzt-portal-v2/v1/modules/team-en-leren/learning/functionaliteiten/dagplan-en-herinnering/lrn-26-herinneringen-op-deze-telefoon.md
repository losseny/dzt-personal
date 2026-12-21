# LRN-26 Herinneringen op deze telefoon aan- en uitzetten

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stagiair meldt zelf een toestel aan voor de herinnering bij een openstaande les, of zet het uit. De servicewerker vernieuwt een omgewisseld abonnement zelf.
- **Stand in v1:** de kaart staat alleen op `learning.dztechnologies.dev`, niet op het portaal of `app.` (`learning.js:368-371`). Of de herinnering echt verstuurd wordt, hangt aan de flags (LRN-27); de kaart zegt het als de herinneringen nog niet aan staan (`learning.js:405`) `[gecontroleerd]`.
- **Wie:** wie een profiel en een dagplan heeft, niet de agent; alleen eigen toestellen (`learning/routes.mjs:372-382`).
- **Schermen:** kaart Herinneringen op het startscherm (`learning.js:369-409`); `learning/sw.js:47-58` (abonnement vernieuwen).
- **Routes, functie of taak:** `GET /api/learningpush` (`learning/routes.mjs:372-378`); `POST /api/learningpush` (`learning/routes.mjs:379-398`).
- **Regels:**
  - De ontvanger komt altijd van het toestel zelf, nooit als invoer van een ander (`learning/routes.mjs:370-371`).
  - Uitzetten kan altijd en wist het toestel met `learning = true` (`learning/routes.mjs:384-387`).
  - Aanzetten vraagt een ingerichte push-sleutel, anders 503; de inschrijving wordt gekeurd door `keurInschrijving` (`learning/routes.mjs:388-390`).
  - Een toestel dat op een ander account staat, geeft 409 (`learning/routes.mjs:393-396`).
  - Op de iPhone alleen vanaf het beginscherm (`learning.js:403`).
  - Geen bon (`server.mjs:1116`).
- **Gegevens:** schrijft `push_toestel` (kolom `learning`), `app_users`.
- **Toets:** `learning/toets.mjs:778`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningpush'`, `'POST /api/learningpush'` | `learning/routes.mjs:372`, `learning/routes.mjs:379` |
| `herinnerKaart` | `learning.js:369` |
| `pushsubscriptionchange` in de werker | `learning/sw.js:47` |
