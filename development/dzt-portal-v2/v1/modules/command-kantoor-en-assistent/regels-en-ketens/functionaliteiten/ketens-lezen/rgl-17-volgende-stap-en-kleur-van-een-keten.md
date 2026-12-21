# RGL-17 De volgende stap en de kleur van een keten

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per zakelijke keten die niet klaar is bepaalt het systeem de volgende stap, een kleur (rood, oranje, groen of grijs) met een reden, het aantal klare stappen en de soort van de volgende stap (plannen, mail, wacht of overig). De ketens staan gesorteerd: rood, oranje, groen, grijs, dan op naam.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** het scherm Ketens (RGL-20), Open en Vandaag (module Vandaag en dag), het Kantoor (module Kantoor-motor), de briefing (`assistent/briefing.mjs:139`).
- **Routes, functie of taak:** `bouwKetens` (`ketens/kern.mjs:74-91`), `volgendeStap` (`ketens/kern.mjs:44-47`), `beoordeel` (`ketens/kern.mjs:50-66`), `stapSoort` (`ketens/kern.mjs:35-41`), `leesKetens` (`ketens/routes.mjs:62-65`).
- **Regels:**
  - Alleen ketens met Domein `DZT` die niet `Klaar` zijn; privé verschijnt niet (`ketens/kern.mjs:78`).
  - Volgende stap: de stap op `Huidige stap` met het laagste stapnr, anders de eerste die niet `Klaar` is (`ketens/kern.mjs:44-47`).
  - Kleur (`ketens/kern.mjs:50-66`): `Gepauzeerd` = grijs (`null`); rood bij open stappen zonder huidige stap en zonder stap op `Te bevestigen`, bij twee huidige stappen of een verstreken deadline van keten of volgende stap; oranje bij een deadline binnen `NADERT` (7) dagen, een stap op `Te bevestigen`, meer dan `STIL` (7) dagen geen beweging, of alle stappen klaar en de keten niet; anders groen (`ketens/kern.mjs:29`).
  - Soort: `plannen` op een vaste lijst woorden in het stapdeel van de naam; `mail` bij Kind `draft` of een mailwoord; `wacht` bij Kind `wait`; anders `overig` (`ketens/kern.mjs:35-41`).
  - De dag is die van Amsterdam (`ketens/routes.mjs:9`, `ketens/routes.mjs:64`).
- **Gegevens:** geen tabel; rijen uit RGL-16.
- **Toets:** `ketens/toets.mjs:29` (kern), `ketens/toets.mjs:435` (soort stap).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bouwKetens`, `beoordeel`, `volgendeStap`, `stapSoort` | `ketens/kern.mjs:74`, `ketens/kern.mjs:50`, `ketens/kern.mjs:44`, `ketens/kern.mjs:35` |
