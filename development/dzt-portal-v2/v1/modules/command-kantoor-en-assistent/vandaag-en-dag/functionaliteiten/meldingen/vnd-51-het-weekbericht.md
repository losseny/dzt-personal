# VND-51 Het weekbericht op maandag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op maandag is de ochtendbundel het weekbericht: hoeveel klantdagen en trainingsdagen deze week, met de aantallen van de ochtendbundel.
- **Stand in v1:** achter de flag `cc.push.week` (beginwaarde zoals de bundels, `migraties/511-bundels.sql:25`).
- **Wie:** de toestellen van de eigenaar.
- **Schermen:** de pushmelding met titel "Je week" (`meldingen/bundel.mjs:79`).
- **Routes, functie of taak:** in `bundelKern` (`meldingen/bundel.mjs:200`); `bundelTekst('week', …)` (`meldingen/bundel.mjs:58-80`); de week uit `GET /api/moment` (`dag/routes.mjs:482-483`, `vandaag/moment.mjs:91`). De schakelaar zet de eigenaar op de server met `npm run meldingen -- aan|uit week` (`scripts/meldingen.mjs:6`, `scripts/meldingen.mjs:16-17`, `scripts/meldingen.mjs:29`); de stand lezen: VND-59.
- **Regels:**
  - Eén melding, beide soorten vastgelegd; is één soort vlak voor de verzending gepauzeerd, dan gaat alleen de andere (`meldingen/bundel.mjs:200-223`).
  - Zonder gelezen week: "niet alles gelezen" (`meldingen/bundel.mjs:72-73`).
  - De denktank kan in het weekbericht een vraag leveren (`dag/denktank.mjs:2-4`); waar dat in de code gebeurt, is niet gevonden in de gelezen bestanden `[onbekend]`.
- **Gegevens:** `push_dag`.
- **Toets:** `meldingen/toets.mjs:216`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Week in `bundelKern` en `bundelTekst` | `meldingen/bundel.mjs:58-80`, `meldingen/bundel.mjs:200` |
| De schakelaar zetten (script) | `scripts/meldingen.mjs:16-31` |
