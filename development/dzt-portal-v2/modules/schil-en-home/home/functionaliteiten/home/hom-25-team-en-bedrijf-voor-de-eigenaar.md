# HOM-25 Team en bedrijf voor de eigenaar: wat vastloopt

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Regels die alleen verschijnen als er iets speelt: open beveiligingsmeldingen, werk zonder eigenaar, tickets die te lang niet zijn opgepakt, orders waar de inkoop stil ligt en werk dat vastloopt. De regels over werk klappen open met per stuk een knop.
- **Stand in v1:** aan (`portaal/portaal.js:98-145`, `portaal/portaal.js:468`). `[gecontroleerd]`.
- **Wie:** De eigenaar met de rustige Home (`portaal/portaal.js:385`, `portaal/portaal.js:468`).
- **Schermen:** Home, rechterkolom; in de persoonlijke Home onder Team en bedrijf (`portaal/portaal.js:731`).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/beveiliging`, `GET /api/werkwie`, `GET /api/supportdienst`, `GET /api/orders`, `GET /api/overzicht`. Schrijft op een klik `PUT /api/werk/:id` of `PUT /api/projectstappen/:id` (Op mijn naam), `POST /api/werk/:id/oppakken` (Ik pak hem op), `POST /api/werkupdate` (Vraag update) (`portaal/portaal.js:102-145`).
- **Regels:** Elk blok laadt los; een bron die faalt laat zijn blok weg (`portaal/portaal.js:102`, `portaal/portaal.js:110`, `portaal/portaal.js:122`, `portaal/portaal.js:129`, `portaal/portaal.js:134`). Beveiliging telt de standen `schaduw` en `nieuw`; rood als er een misbruikt is (`portaal/portaal.js:103-106`). Zonder eigenaar telt werk zonder `wie` dat niet op `backlog` staat; getoond worden hooguit twaalf die over de datum zijn, of zonder zulke de eerste acht (`portaal/portaal.js:111-116`). Op mijn naam staat er alleen als de route `schrijver: 'portaal'` meldt (`portaal/portaal.js:115`). Niet opgepakt telt tickets met `trap` van twee of hoger; hooguit acht (`portaal/portaal.js:123-125`). Inkoop telt orders met het signaal `inkoop_stil` en telt hun nettobedrag op (`portaal/portaal.js:130-132`). Vastgelopen werk komt uit het veld `radar` (`portaal/portaal.js:140-144`). De eerste drie zaken waar de eigenaar aan zet is, gaan mee in Vandaag te doen (`portaal/portaal.js:135-139`).
- **Gegevens:** Leest en schrijft via routes van Beveiliging, Werk, Orders en Open.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`; de routes zelf zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `eigenaarBlokken` | `portaal/portaal.js:98` |
| `vouw`, `werkRij`, `werkKnop`, `werkLink` | `portaal/portaal.js:76-85` |
| `baasBlok` | `portaal/portaal.js:468` |
