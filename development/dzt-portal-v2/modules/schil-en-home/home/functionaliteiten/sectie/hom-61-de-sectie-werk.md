# HOM-61 De sectie Werk: uren, service, projecten en notities

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Vier tegels (Uren, Service, Projecten, Notities) en hooguit twee grafieken: uren per week als lijn en tickets per week als staven.
- **Stand in v1:** aan (`sectie/sectie.mjs:61-105`). `[gecontroleerd]`.
- **Wie:** Uren met `uur.eigen`; Service met `werk.gebruiken` of `werk.eigen`; Projecten met `werk.gebruiken`; Notities alleen de eigenaar (`sectie/sectie.mjs:62-68`).
- **Schermen:** `/#sectie/werk`.
- **Routes, functie of taak:** `GET /api/sectie?naam=werk`; leest intern `GET /api/weken`, `GET /api/mijnwerk`, `GET /api/werkprojecten`, `GET /api/projectaandacht`, `GET /api/notities` (`sectie/sectie.mjs:64-68`).
- **Regels:** Uren: het totaal van deze week met de norm erbij; de toon is `let` als er nog niets staat en het dinsdag tot en met vrijdag is; de reeks is acht weken in uren met één decimaal (`sectie/sectie.mjs:79-83`). Service: het aantal open tickets uit Nu, Wacht en Later; rood als er een met prioriteit 1 bij zit (`sectie/sectie.mjs:85-87`). De ticketreeks wordt alleen gelezen als Mijn werk lukte; de eigenaar telt alle tickets, ieder ander alleen die op zijn naam (`sectie/sectie.mjs:71-76`). Afgerond telt op de laatste wijziging van een dicht ticket; het commentaar noemt dat er geen sluitdatum is (`sectie/sectie.mjs:70`, `sectie/sectie.mjs:74-75`). Projecten: de eigenaar vraagt `filter=lopend`, ieder ander `filter=mijn`; rood bij een rood project, `let` bij aandacht of bij projecten zonder uitvoerder (`sectie/sectie.mjs:66`, `sectie/sectie.mjs:89-92`). Notities: het aantal dat deze week is bijgewerkt, met een reeks op de maakdatum (`sectie/sectie.mjs:94-96`).
- **Gegevens:** Leest `werkitem` (soort, `toegewezen_aan`, `gemaakt`, `gewijzigd`, `status`); de rest via andere routes.
- **Toets:** `sectie/toets.mjs:51` (de eigenaar), `sectie/toets.mjs:63` (het team: eigen getallen, geen notities, geen geld).
- **Zekerheid:** `[gecontroleerd]`; `DICHT_SQL` in `werk/kern.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werk()` | `sectie/sectie.mjs:61` |
| De query op `werkitem` | `sectie/sectie.mjs:71-76` |
| `wekenTot`, `perWeek` | `sectie/sectie.mjs:24`, `sectie/sectie.mjs:26` |
