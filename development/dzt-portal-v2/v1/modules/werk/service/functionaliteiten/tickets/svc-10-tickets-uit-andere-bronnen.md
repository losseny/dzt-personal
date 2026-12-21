# SVC-10 Tickets uit andere bronnen (`maakTicket`)

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één functie die een ticket maakt met een eigen SER-nummer, voor de hand (SVC-09) en voor elke automatische bron: de intake, de brug, storingen, terugkerende tickets, Nieuwe klus, Toch ticket en modules buiten Service.
- **Stand in v1:** geen eigen flag; elke aanroeper heeft zijn eigen voorwaarden. `[gecontroleerd]`.
- **Wie:** de aanroeper keurt de velden en schrijft de audit (`werk/routes.mjs:92`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakTicket` (`werk/routes.mjs:94-110`). Aanroepers in deze module: `werk/routes.mjs:634`, `werk/support.mjs:133`, `werk/support.mjs:344`, `werk/spiegel.mjs:316`, `werk/storing.mjs:247`, `werk/storing.mjs:312`, `werk/terugkerend.mjs:40`, `klus/templates.mjs:99`. Daarbuiten: `vandaag/doorzet.mjs`, `mail/notion-todo.mjs`, `care/ronde.mjs`, `care/rapport.mjs`, `deel/routes.mjs`, `beveiliging/bot.mjs`, `klantportaal/demo.mjs` (imports, zie [koppelingen](../../koppelingen.md)).
- **Regels:** met `bronRef` hooguit één item per herkomst; bestaat het al, dan dat item met `bestond` (`werk/routes.mjs:95-98`); de unieke index `werkitem_bron` dwingt het af (`migraties/1020-werk.sql:64`). Na een uitgevoerde overdracht krijgt die collega geen ticket meer uit de bronnen `teamticket`, `terugkerend`, `mail`, `intake` of `storing`; het komt zonder eigenaar in Triage (`werk/routes.mjs:99-102`). De sleutel is `SER-` plus `nextval('werk_ser')`; bestaat die al (ook als oude sleutel), dan 409 en niets aangemaakt (`werk/routes.mjs:103-105`). Status Triage zonder eigenaar, anders Te doen (`werk/routes.mjs:108`). De inbox meldt de eigenaar via de trigger (`werk/routes.mjs:92`, `migraties/1080-inbox.sql:38-47`). De toegestane bronnen staan in een CHECK, laatst `migraties/1435-securitybot.sql:66-67`.
- **Gegevens:** schrijft `werkitem`; leest `werk_overdracht`, `werk_alias`; sequence `werk_ser`.
- **Toets:** `werk/toets-service.mjs` (gelijktijdig tickets maken); `werk/toets-a.mjs`; `werk/toets-storing.mjs`.
- **Zekerheid:** `[gecontroleerd]`; de aanroepers buiten Service zijn alleen als import gezien.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakTicket` | `werk/routes.mjs:94` |
| index `werkitem_bron`, sequence `werk_ser` | `migraties/1020-werk.sql:64`, `migraties/1020-werk.sql:30` |
| trigger `werkitem_inbox` | `migraties/1080-inbox.sql:38` |
