# Privé: open vragen en niet onderzocht

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (de eigenaar of de opsteller van de v2)

- Welke schakelaars staan in productie aan? De beginwaarden zijn uit, behalve `cc.financien`; de stand in productie is `[onbekend]`.
- Hoe staat het Fit-plan in productie, nu de import is weggehaald (`scripts/fit.mjs:4`)? Moet een nieuw plan kunnen worden ingelezen?
- Hoort Verbouwing in het menu te staan als de schakelaar uit staat (`app.js:567`)?
- Mag het rapport lopen als Groei uit staat (`groei/rapport.mjs:222`, `migraties/1010-groei-rapport.sql:23`)?
- Welke `CLAUDE.md` bedoelt `groei/rapport.mjs:7` met de sectie "Leiderschapsrapport"? En welk bestand leest het rapport op
  `groei/rapport.mjs:23`?
- Hoort Strategie, net als Fit, Verbouwing en Groei, buiten de bedrijfsback-up te blijven? Nu gaat het mee (`backup.mjs:136`).
- Horen privé-onderdelen in v2 bij hetzelfde portaal, of apart? (Alleen als vraag; dit document beslist niets.)

## Buiten de code

- De zinnenbibliotheek van de coach (`fit/coach.mjs:26`) en het bestand van het rapport (`groei/rapport.mjs:23`) staan buiten de repo en
  zijn niet bekeken.
- De map `plannen/` waar de code naar verwijst (`groei/leren.mjs:2`).
- Of de Fit-coach en het rapport in productie pushes versturen (vapid-sleutels, toestellen).

## Niet onderzocht

- De inhoud van `groei/start.mjs`, `groei/route.mjs`, `groei/leerlijnen.mjs`, `strategie/kern.mjs:10-12`, `financien/kern.mjs:18-23` en de
  tabellen (privé-inhoud, afspraak van deze module).
- De keuring en de prompts in detail: `groei/leren.mjs:60-230`, `groei/rapport.mjs:131-181`, `fit/coachkern.mjs:98-350` en `400-475`.
- De rekenregels van Financiën in detail: `financien/kern.mjs:140-247` en `272-363`.
- De schermen in Learning (`learning.js:860-1309`, `learning/ceo.mjs`) en de gedeelde leermotor `leren/motor.mjs`.
- De rest van `scripts/groei.mjs` en `scripts/strategie.mjs` na de kop.
- De schermcode van Groei regel voor regel (`app.js:9437-9662`).
