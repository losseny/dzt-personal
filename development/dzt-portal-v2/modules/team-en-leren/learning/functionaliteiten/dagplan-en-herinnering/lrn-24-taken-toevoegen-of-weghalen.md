# LRN-24 De begeleider voegt taken toe of haalt ze weg

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de begeleider of de eigenaar zet "Meelopen" of een eigen taak op een werkdag van een stagiair (vandaag of later), of haalt een taak van het plan.
- **Stand in v1:** aan voor stagiairs met een dagplan `[gecontroleerd]`.
- **Wie:** de eigenaar of de begeleider van die stagiair, nooit bij zichzelf en nooit de agent (`learning/routes.mjs:668-672`); RLS `team_nieuw`, `team_weg` (`migraties/995-dagplan.sql:30-31`).
- **Schermen:** per stagiair in `#overzicht`, de knoppen Meelopen en Taak en het kruisje met Ongedaan (`learning.js:437-438`, `learning.js:452-454`).
- **Routes, functie of taak:** `POST /api/learning` met `dagerbij` of `dagweg` (`learning/routes.mjs:666-695`).
- **Regels:**
  - Toevoegen: soort `meelopen` of `eigen`; dag een werkdag van vandaag tot 28 dagen vooruit; titel 3 tot 120 tekens; tijd 5 tot 600 minuten, standaard 120 bij meelopen en 60 bij een eigen taak; meelopen hooguit één keer per dag (`learning/routes.mjs:676-683`).
  - Weghalen: een toegevoegde taak krijgt `weg_op` en `weg_door`; een taak uit de vaste dagvorm krijgt een rij met `weg_op`; een afgevinkte taak kan alleen de stagiair terugdraaien (`learning/routes.mjs:685-692`).
  - De schil wacht 10 seconden met Ongedaan (`learning.js:52-60`).
- **Gegevens:** schrijft `learning.dagtaak`.
- **Toets:** `learning/toets.mjs:701`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'dagerbij'`, `case 'dagweg'` | `learning/routes.mjs:666` |
| `dagplanKaart` met `gid` | `learning.js:415` |
