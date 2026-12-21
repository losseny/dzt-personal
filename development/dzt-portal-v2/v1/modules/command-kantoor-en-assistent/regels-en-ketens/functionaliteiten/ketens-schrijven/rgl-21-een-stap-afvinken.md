# RGL-21 Een stap afvinken

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar vinkt de volgende stap van een keten af. De stap gaat op Klaar (met Afgevinkt), de stap daarna van Open naar Huidige stap. Is er geen open stap meer, dan gaat de keten op Klaar. Overal wordt Laatste beweging vandaag.
- **Stand in v1:** aan; vraagt een lees- en een schrijfsleutel (`ketens/schrijf.mjs:69-70`). `[gecontroleerd]`.
- **Wie:** de eigenaar via de route (`ketens/routes.mjs:130`). Het Kantoor roept `vinkAf` ook aan na een Ja van de eigenaar op een voorstel (`kantoor/motor.mjs:606`, module Kantoor-motor).
- **Schermen:** Ketens, knop Afvinken met bevestiging (`app.js:8440-8447`, `app.js:8517`); Open en Vandaag, als actie op een zaak, eventueel samen met mail en todo (`app.js:7993-8001`, `app.js:7815`).
- **Routes, functie of taak:** `POST /api/ketens` met `{ afvinken: { keten, stap } }` (`ketens/routes.mjs:163-167`); `vinkAf` (`ketens/schrijf.mjs:66-89`), `planAfvinken` (`ketens/schrijf.mjs:26-49`), `statusPayload` (`ketens/schrijf.mjs:17-20`).
- **Regels:**
  - Keten en stap: 32 hex, anders 400 (`ketens/schrijf.mjs:15`, `ketens/schrijf.mjs:68`).
  - Eerst vers lezen zonder geheugen (`ketens/schrijf.mjs:52`, `ketens/schrijf.mjs:71`); de keten moet zakelijk zijn en niet op Klaar of Gepauzeerd; de stap moet nog de volgende zijn (`ketens/schrijf.mjs:27-33`). Anders 409.
  - Alleen de huidige stap of een stap op Te bevestigen; met `maakHuidig` (alleen vanuit het Kantoor) ook een stap op Open of Wacht (`ketens/schrijf.mjs:36-38`).
  - De stap erna wordt alleen huidig als hij op Open staat (`ketens/schrijf.mjs:44`).
  - Na het schrijven teruglezen per pagina; wijkt het af, dan 502 (`ketens/schrijf.mjs:83-86`). Notion-fout: 502 (`ketens/schrijf.mjs:80`).
  - Audit `keten.afgevinkt` met stap en `ketenKlaar`, alleen ids (`ketens/routes.mjs:166`).
  - Nooit titels, notities of verwijderen (commentaar `ketens/schrijf.mjs:5-7`).
- **Gegevens:** schrijft Status, Afgevinkt en Laatste beweging van de pagina's (Notion of `crm_pagina`); schrijft `audit_event`.
- **Toets:** `ketens/toets.mjs:101` (plan), `ketens/toets.mjs:111` (lezen, schrijven, teruglezen), `ketens/toets.mjs:184` (met maak huidig), `ketens/toets-db.mjs:46`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vinkAf`, `planAfvinken`, `statusPayload` | `ketens/schrijf.mjs:66`, `ketens/schrijf.mjs:26`, `ketens/schrijf.mjs:17` |
| Het deel `afvinken` van de route | `ketens/routes.mjs:163` |
