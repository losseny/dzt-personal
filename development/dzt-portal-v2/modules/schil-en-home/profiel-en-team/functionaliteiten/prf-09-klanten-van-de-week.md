# PRF-09 Klanten van de week

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij Je dag staat een korte lijst van de klanten waar de persoon deze week mee te maken heeft, afgeleid uit zijn eigen tickets en afspraken, met de titels van zijn tickets en voor wie geen stagiair is de open afspraken uit het dossier.
- **Stand in v1:** het gegeven zit in het antwoord van `GET /api/jedag`, zonder flag (`team/jedag.mjs:118-127`). Het scherm staat in Command en is op het portaal doorgestuurd (PRF-14). `[gecontroleerd]`.
- **Wie:** als PRF-07. De eigenaar krijgt een lege lijst (`team/jedag.mjs:186`). De watchtower krijgt de klanten niet: `kaart` geeft ze niet door (`team/jedag.mjs:153-155`).
- **Schermen:** Command, `#jedag`, het blok Klanten deze week (`app.js:1399-1401`).
- **Routes, functie of taak:** onderdeel van `GET /api/jedag`: `klantenVanWeek` (`team/jedag.mjs:81-87`) en het dossierdeel in `voor` (`team/jedag.mjs:118-125`).
- **Regels:** Een klant komt alleen in de lijst als `klantVan` hem herkent in de titel van een eigen ticket of in de titel of plek van een eigen zakelijke afspraak van deze week (`team/jedag.mjs:84-85`). Hooguit 8 klanten en per klant hooguit 5 tickettitels (`team/jedag.mjs:83`, `team/jedag.mjs:86`). De lijst waartegen wordt vergeleken is `klant` met `actief` (`team/jedag.mjs:118`). Voor wie geen stagiair is: per klant hooguit 5 teksten uit `dossier_item` met soort `afspraak` en stand `open` of `ja`, nieuwste eerst (`team/jedag.mjs:121-124`). Het commentaar noemt als grens: nooit de hele klantenlijst, financiën, offertes of prijzen (`team/jedag.mjs:10-11`).
- **Gegevens:** leest `klant`, `dossier_item`.
- **Toets:** `learning/toets.mjs:1091` (het blok Je dag per rol).
- **Zekerheid:** `[gecontroleerd]`; `klantVan` (`dag/voorbereiding.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantenVanWeek` | `team/jedag.mjs:81` |
| het dossierdeel in `voor` | `team/jedag.mjs:121` |
| het blok in `toonJeDag` | `app.js:1399` |
