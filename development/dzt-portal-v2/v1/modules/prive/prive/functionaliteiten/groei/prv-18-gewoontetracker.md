# PRV-18 Groei: de gewoontetracker

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gewoonte per dag afvinken (of toch niet). Het scherm toont per gewoonte de reeks dagen op rij en een korte aanmoediging.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`, Gewoontes vandaag (`app.js:9729-9749`, `app.js:9758`); de reeks rekent het scherm uit (`grReeks`,
  `app.js:9375`); de aanmoediging komt uit een vaste lijst op het scherm (`app.js:9746`).
- **Routes, functie of taak:** `POST /api/groei` met `{ gedaan: { stap_id, dag, aan } }` (`groei/routes.mjs:222-232`).
- **Regels:**
  - Alleen een stap van soort `gewoonte` (`groei/routes.mjs:228`).
  - Alleen vandaag of de afgelopen zeven dagen, nooit in de toekomst (`groei/routes.mjs:224-225`).
  - `aan: true` voegt een rij toe (dubbel = één), `aan: false` haalt hem weg (`groei/routes.mjs:229-230`).
  - Het scherm stuurt altijd de dag van vandaag (`app.js:9746`); eerdere dagen alleen via de API.
- **Gegevens:** schrijft `personal_groei.afvink`; leest `personal_groei.stap`.
- **Toets:** `groei/toets.mjs:304`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'gedaan'` | `groei/routes.mjs:222` |
| `grReeks` | `app.js:9375` |
