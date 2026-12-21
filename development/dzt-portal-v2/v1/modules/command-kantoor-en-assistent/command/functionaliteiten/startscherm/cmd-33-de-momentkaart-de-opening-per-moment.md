# CMD-33 De momentkaart: de opening per moment

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan het startscherm een kaart die past bij het moment van de dag (ochtend, sport, na het sporten, na de lunch, onderweg,
  afronden, werkblok, lunch, sales, pauze, training, afsluiten, avond, reis, vrij, meeting, privé, rustig): een kop, regels met een
  icoon, knoppen en bij logistiek een vaste rij ronde knoppen. De kaart is in te klappen en voor te lezen.
- **Stand in v1:** aan. Praat met Chief, Notities en Maak todo's vallen weg zolang `GEEN_CHAT` aan staat (`app.js:7280-7281`).
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de groet op `#vandaag` (`openingEl`, `app.js:7233-7308`).
- **Routes, functie of taak:** `jeDag.opening` (`jedag.js:363-680`); het moment uit `GET /api/moment` (module vandaag-en-dag); de bronnen
  `GET /api/dag`, `/api/reis`, `/api/denktank`, `/api/fit` per moment met een eigen houdbaarheid (`app.js:6978-6996`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-62](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-62-de-opening-per-moment.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Code, geen model; een bron die ontbreekt laat zijn regel weg (`jedag.js:176-183`).
  - Privé (Fit, reis) blijft op dit scherm; voorlezen dan alleen met de stem van het toestel (`jedag.js:181`, `app.js:6970-6973`).
  - Hoeveel voorstellen eronder per moment (`MAX`, `jedag.js:185`); strikte momenten (`STRIKT`, `jedag.js:669`).
  - De vaste rij (QR, lijst, Navigeer, pas) alleen onderweg, bij afronden, training, meeting, pauze en reis; hooguit vier, met korte
    labels (`jedag.js:670-677`).
  - Een vertrektijd komt uit de tijd zelf, niet uit de tekst van `/api/dag` (`jedag.js:207-208`).
  - Ingeklapt per moment, onthouden in `localStorage` `mk-dicht` (hooguit twintig) (`app.js:7231-7232`, `app.js:7267-7274`).
  - Het icoon van een regel volgt uit de tekst (`regelIcoon`, `app.js:65-71`).
  - De groet per moment: ochtend (weer, eerste afspraak of dagplan), sport (het schema uit Fit), onderweg (briefing, file, Navigeer, QR),
    afsluiten (wat urgent openstaat, wat vandaag gedaan is, naar huis, "Bevestig je uren van vandaag", morgen), avond (morgen, vertrek,
    voorbereiding, denkvraag), reis en vrij (logistiek uit de reismails, privé), meeting (wie erbij zit, context, vertrek, call-link)
    (`jedag.js:405-642`).
- **Gegevens:** `localStorage` `mk-dicht`; in het geheugen `homeBron`.
- **Toets:** `vandaag/toets-moment.mjs:189` en verder (opening per moment).
- **Zekerheid:** `[gecontroleerd]`; de server die het moment kiest (`vandaag/moment.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `AMS`, `SOORT`, `MAX`, `tijd`, `groetVan` | `jedag.js:184-190` |
| `opening` | `jedag.js:363-680` |
| `openingEl`, `regelIcoon`, `balkIcoon` | `app.js:7233-7308`, `app.js:65-71`, `app.js:96-102` |
| `laadBronnen` | `app.js:6986-6996` |
