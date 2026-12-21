# KTM-46 Vraag DZT voor het team (versie van oktober)

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega stelt een vraag over zijn werk; een model antwoordt uit een context die per rol in code wordt gekozen (stagiair of team): het bedrijfsprofiel, het dagplan, het doel, de klanten van de week, de kennisbank en voor het team ook alle klanten met projecten, afspraken en vragen en het open werk van Service. Het model antwoordt alleen en wijzigt niets.
- **Stand in v1:** uit: het beleid `vraag_team` begon op schaduw (`migraties/1016-vraag.sql:21`) en staat sinds migratie 1344 op uit (`migraties/1344-vraagdzt.sql:35`); uit geeft 404 (`kantoor/vraag.mjs:110`). Opgevolgd door Vraag DZT in `vraagdzt/` (module Assistent en gesprek). `[gecontroleerd]`
- **Wie:** iedere gebruiker behalve de agent (`kantoor/vraag.mjs:110`); de eigenaar leest met `?alle=1` de laatste 50 van iedereen (`kantoor/vraag.mjs:150-157`).
- **Schermen:** het veld Vraag DZT op Je dag (`app.js:1315`, `app.js:1418-1428`); de lijst van het team (`app.js:1518`).
- **Routes, functie of taak:** `GET /api/vraag` en `POST /api/vraag` (`kantoor/vraag.mjs:151-187`), geregistreerd in `server.mjs:646` en `server.mjs:1020`.
- **Regels:** vraag 4 tot 1000 tekens, geen andere velden (`kantoor/vraag.mjs:161-163`); hooguit 20 per dag per persoon (`kantoor/vraag.mjs:30`, `kantoor/vraag.mjs:167-168`). Elke regel van de context met een geldwoord valt weg, voor elke rol (`kantoor/vraag.mjs:26-27`, `kantoor/vraag.mjs:72`); de context is hooguit 60000 tekens (`kantoor/vraag.mjs:31`). Het strategiestuk `kantoor/dzt-voor-het-team.md` gaat alleen mee als de eerste regel "goedgekeurd: ja" zegt (`kantoor/vraag.mjs:34-38`); de inhoud van dat stuk is niet overgenomen. Noemt de vraag een klant die niet in de context van die rol staat, dan geen model (`kantoor/vraag.mjs:89-99`, `kantoor/vraag.mjs:171-176`). Het model zonder gereedschap, hooguit 120 s (`kantoor/vraag.mjs:104-107`). In de schaduw wordt het antwoord op de achtergrond gemaakt en bewaard, één tegelijk en ziet de vrager een vaste zin (`kantoor/vraag.mjs:178-182`). De tabel heeft RLS: de vrager ziet de zijne, de eigenaar alles (`migraties/1016-vraag.sql:15-19`). Geen Idempotency-Key en nooit op het toestel (`server.mjs:1116`, `app.js:5092`). In het log alleen id, rol, code en lengte (`kantoor/vraag.mjs:15`).
- **Gegevens:** schrijft en leest `vraag`; leest `instelling`, `kennis_item`, `learning.profiel`, `klant`, `externe_bron`, `project`, `dossier_item`, `gebruiker`.
- **Toets:** `kantoor/toets-vraag.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakVraagRoutes`, `context`, `vraagPrompt`, `buitenWoorden`, `strategie`, `GELD`, `kiesKennis` | `kantoor/vraag.mjs:103`, `kantoor/vraag.mjs:55`, `kantoor/vraag.mjs:76`, `kantoor/vraag.mjs:94`, `kantoor/vraag.mjs:35`, `kantoor/vraag.mjs:26`, `kantoor/vraag.mjs:42` |
