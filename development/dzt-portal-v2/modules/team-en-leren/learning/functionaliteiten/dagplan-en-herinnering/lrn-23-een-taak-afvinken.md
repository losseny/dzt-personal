# LRN-23 Een taak van het dagplan afvinken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stagiair vinkt een taak van vandaag af met de tijd (die hij mag aanpassen), of draait dat terug. Een afgevinkte taak wordt een urenvoorstel in zijn eigen week. Gelezen, inleveren, een losse opdracht inleveren en Week 0 af vinken de ochtendtaak vanzelf af.
- **Stand in v1:** aan voor wie een dagplan heeft (LRN-22) `[gecontroleerd]`.
- **Wie:** alleen de stagiair zelf, niet de agent (`learning/routes.mjs:636`); RLS `zelf_af`, `zelf_wijzig`, `zelf_terug` (`migraties/995-dagplan.sql:27-29`).
- **Schermen:** de kaart Vandaag (`learning.js:428-431`); Home in het portaal vinkt met dezelfde route (`app.js:1323` voor Command; module Home voor het portaal).
- **Routes, functie of taak:** `POST /api/learning` met `dagvink` (`learning/routes.mjs:633-656`); `vanzelfAf` (`learning/routes.mjs:432-441`); `learning.dagplan_af` voor Uren (`migraties/995-dagplan.sql:36-40`).
- **Regels:**
  - Titel, soort en schatting komen uit het plan van de server, nooit uit het verzoek (`learning/routes.mjs:632`, `learning/routes.mjs:638-641`).
  - Een pooltaak vink je niet af maar pak je op (`learning/routes.mjs:642`, LRN-25).
  - Tijd in hele minuten van 5 tot 600 (`learning/routes.mjs:646`, `migraties/995-dagplan.sql:13`).
  - Terugdraaien kan alleen wat de stagiair zelf afvinkte; een rij die de begeleider toevoegde houdt zijn rij, alleen `af_op` en `af_min` gaan leeg (`learning/routes.mjs:651-653`).
  - Vanzelf afvinken gebruikt het plan van voor de handeling en doet niets als de taak al af is of door de begeleider is toegevoegd (`learning/routes.mjs:432-441`).
  - Uren leest de afgevinkte taken via `learning.dagplan_af` en maakt er voorstellen van met de vaste project- en taakkeuze in `UREN` (`uren.mjs:624-631`, `learning/dagplan.mjs:39`; module Uren).
- **Gegevens:** schrijft `learning.dagtaak`.
- **Toets:** `learning/toets.mjs:701`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'dagvink'`, `vanzelfAf` | `learning/routes.mjs:633`, `learning/routes.mjs:436` |
| `learning.dagplan_af` | `migraties/995-dagplan.sql:36` |
| `dagplanVoorstellen` (Uren) | `uren.mjs:624` |
