# RGL-24 Pak op: een mailgesprek wordt een keten

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt van een gesprek in DZT Mail een zakelijke keten met een eerste doe-stap op Huidige stap. Staat er al een keten op dat Gmail-gesprek, dan wordt die gekoppeld (en krijgt hij een eerste stap als hij er nog geen had). De koppeling komt in `keten_mail`; DZT Mail maakt daarna geen todo meer van het gesprek.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de eigenaar (`ketens/routes.mjs:130-131`). De knoppen in het scherm kijken naar `cc.eigenaar` en een hard e-mailadres (`app.js:4197`, namen niet overgenomen).
- **Schermen:** het gesprek in DZT Mail, knop Pak op als keten (`app.js:4196-4201`); de mailwerklijst, actie `keten` (`app.js:5520-5527`, `app.js:5804`); de functie `ketenPakOp` met bevestiging (`app.js:8450-8457`).
- **Routes, functie of taak:** `POST /api/ketens` met `{ pakOp: { thread } }` (`ketens/routes.mjs:131`); `pakOpUitMail` (`ketens/routes.mjs:84-97`), `pakOp` (`ketens/schrijf.mjs:114-146`), `planPakOp` (`ketens/schrijf.mjs:100-107`).
- **Regels:**
  - `thread` is een uuid van `mail_threads`, anders 400 (`ketens/routes.mjs:85`). Onderwerp, Gmail-thread en taak komen uit de database, nooit uit het verzoek (`ketens/routes.mjs:86-87`).
  - Al opgepakt: 409 met code `al_opgepakt` (`ketens/routes.mjs:89`). Nog niet gewogen: 409 (`ketens/routes.mjs:90`). Privé: 409 (`ketens/routes.mjs:91`).
  - Twee ketens op één Gmail-thread of een privéketen op de thread: 409 (`ketens/schrijf.mjs:102`, `ketens/schrijf.mjs:105`).
  - Nieuwe keten: Naam uit het onderwerp (hooguit 120 tekens, anders `Mail zonder onderwerp`), Type Keten, Domein DZT, Gmail Thread ID (`ketens/schrijf.mjs:132-134`).
  - Eerste stap: naam uit de taak van de weging (hooguit 110 tekens, anders `Afhandelen`), Stapnr 1, Huidige stap, Laag `3 Doe`, Kind `do`, Eigenaar vast in de code, Domein DZT (`ketens/schrijf.mjs:135-141`, naam niet overgenomen).
  - Vers teruglezen van keten en stap; wijkt het af, dan 502 (`ketens/schrijf.mjs:143-144`).
  - Rij in `keten_mail` met `gemaakt` en `gekoppeld_door`; `vergeetVragen()` van het Kantoor; audit `keten.opgepakt` (`ketens/routes.mjs:93-95`).
- **Gegevens:** leest `mail_threads`, `mail_weging`, `keten_mail`; schrijft `keten_mail`, `audit_event` en pagina's (Notion of `crm_pagina`).
- **Toets:** `ketens/toets.mjs:206`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pakOpUitMail` | `ketens/routes.mjs:84` |
| `pakOp`, `planPakOp` | `ketens/schrijf.mjs:114`, `ketens/schrijf.mjs:100` |
