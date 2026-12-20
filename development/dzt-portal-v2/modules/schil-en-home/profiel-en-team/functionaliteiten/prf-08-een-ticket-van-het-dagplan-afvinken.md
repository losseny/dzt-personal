# PRF-08 Een ticket van het dagplan afvinken

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een plan heeft vinkt een ticket van vandaag af met een aantal minuten, of zet het vinkje terug. Volgens het commentaar wordt een afgevinkt ticket een urenvoorstel in de eigen week (`team/jedag.mjs:12`).
- **Stand in v1:** de route is aan, zonder flag (`team/jedag.mjs:246-266`). Het enige scherm dat het aanbiedt is `#jedag` in Command, dat op het portaal is doorgestuurd (PRF-14); `portaal/portaal.js` stuurt naar `POST /api/jedag` alleen `gelezen` (`portaal/portaal.js:1145`). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker behalve de agent en de eigenaar (`team/jedag.mjs:192`, `team/jedag.mjs:247`), mits hij vandaag een plan heeft (`team/jedag.mjs:253`). `POST /api/jedag` staat niet in `STAGIAIR_ROUTES` (`server.mjs:327-336`).
- **Schermen:** Command, `#jedag`: het vinkje voor een ticket (`app.js:1332-1338`).
- **Routes, functie of taak:** `POST /api/jedag` met `{ vink: { sleutel, af, min } }` (`team/jedag.mjs:246-266`). Dezelfde route dient ook PRF-10, PRF-11 en PRF-12; een verzoek bevat precies een van de vijf handelingen (`team/jedag.mjs:194-195`).
- **Regels:** Alleen `sleutel`, `af` en `min` zijn toegestaan (`team/jedag.mjs:249-250`). Zonder plan 409 (`team/jedag.mjs:253`). De taak moet in de tickets of de triage van het plan van vandaag staan, anders 404 (`team/jedag.mjs:254-255`); titel, soort en schatting komen uit het plan van de server, niet uit het verzoek (`team/jedag.mjs:246`, `team/jedag.mjs:260-261`). Afvinken: niet twee keer (409); de tijd is `min` of anders de schatting, in hele minuten van 5 tot en met 600 (`team/jedag.mjs:257-259`); er komt een rij in `learning.dagtaak` met `af_op` en `af_min` (`team/jedag.mjs:260-261`). Terugzetten: alleen als het af was; de rij wordt gewist als `door` leeg is (`team/jedag.mjs:263-264`). De route zet `learning.ik` en `learning.eigenaar` voor de RLS (`team/jedag.mjs:197`). Geen bon in `command_receipt` (`server.mjs:1116`). Het urenvoorstel zelf leest de module Uren met `learning.dagplan_af` (`uren.mjs:626-629`).
- **Gegevens:** schrijft en wist `learning.dagtaak`.
- **Toets:** `learning/toets.mjs:1135-1137`.
- **Zekerheid:** `[gecontroleerd]`; `taakIn` (`learning/dagplan.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de tak `vink` in `'POST /api/jedag'` | `team/jedag.mjs:246` |
| `tvink`, `ticketRij` | `app.js:1332`, `app.js:1337` |
| `learning.dagplan_af` in Uren | `uren.mjs:629` |
