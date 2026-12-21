# CHT-02 Gesprekken en collega's lezen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van je eigen gesprekken met per gesprek de andere leden, het laatste moment en het aantal ongelezen berichten, plus de lijst van collega's met wie je een gesprek kunt beginnen.
- **Stand in v1:** aan.
- **Wie:** teamlid (CHT-01).
- **Schermen:** de lijst in het scherm Chat (`chatLijst`, `werk/scherm.js:4564-4568`; `chatGesprekken`, `werk/scherm.js:4555-4563`); ook gebruikt door de teller in het menu (`dzt-schil.js:724`) en door het venster van de inbox (`inbox/inbox.js:96`).
- **Routes, functie of taak:** `GET /api/chat` (`chat/routes.mjs:160-168`).
- **Regels:**
  - Alleen gesprekken waarvan de aanvrager lid is, hooguit 100, op `laatste` aflopend (`chat/routes.mjs:163-165`).
  - `met` is de lijst van namen van de andere leden, op naam (`chat/routes.mjs:45-46`).
  - `ongelezen` telt berichten met een id boven `gelezen_tot` van de aanvrager, antwoorden in een draadje meegeteld (`chat/routes.mjs:164`). Een eigen bericht telt niet: de trigger zet `gelezen_tot` van de schrijver op zijn eigen bericht (`migraties/1081-chat.sql:33`).
  - `collegas`: alle teamleden behalve de aanvrager, op naam zonder hoofdletters (`chat/routes.mjs:166`).
  - Het scherm toont een groep als `# <naam>` met de leden eronder, een gesprek met één collega met zijn naam; bij ongelezen staat er een rode teller (`werk/scherm.js:4557-4560`).
- **Gegevens:** leest `chat_lid`, `chat_gesprek`, `chat_bericht`, `gebruiker`.
- **Toets:** `chat/toets.mjs:34`, `chat/toets.mjs:54`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/chat'`, `met` | `chat/routes.mjs:160`, `chat/routes.mjs:45` |
| `chatGesprekken`, `chatLijst` | `werk/scherm.js:4555`, `werk/scherm.js:4564` |
