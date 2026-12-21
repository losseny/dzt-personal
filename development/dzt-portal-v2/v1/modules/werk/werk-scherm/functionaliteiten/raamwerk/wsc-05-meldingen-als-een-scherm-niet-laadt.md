# WSC-05 Meldingen als een scherm niet laadt

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** lukt het laden van een scherm niet, dan toont de schil één kaart met de reden: offline zonder kopie (met de projecten die wel op het toestel staan), iets dat niet bestaat of niet van jou is, de module die voor jou niet aan staat, of een andere fout.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** elk scherm in de schil (`#main`).
- **Routes, functie of taak:** het `catch`-deel van `toon()` (`werk/scherm.js:5010-5024`).
- **Regels:**
  - Offline (de fout heeft `offline`): de tekst van de fout, de projecten op dit toestel met de tijd sinds wanneer, of de uitleg dat je een project offline beschikbaar maakt zolang er verbinding is; daaronder de knop Wacht op verbinding (`werk/scherm.js:5014-5019`).
  - 404 op een project, documentatie, klant, gesprek of Gedeeld: "Dit bestaat niet (meer), of het is niet voor jou." met een link naar Mijn werk (`werk/scherm.js:5021-5023`).
  - 404 op elk ander scherm: "DZT <naam> staat (nog) niet aan voor jouw account." (`werk/scherm.js:5023`).
  - Elke andere fout: "Laden lukte niet: <reden>" (`werk/scherm.js:5023`).
  - Een fout van een oudere beurt wordt niet getoond (`werk/scherm.js:5011`, `werk/scherm.js:5016`).
  - Bij een fout gaat Volgende in de kop weg (`werk/scherm.js:5012`).
- **Gegevens:** IndexedDB `project` (de lijst op het toestel).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; welke route bij welk scherm 404 geeft, staat in de modules van die routes.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De meldingen | `werk/scherm.js:5010-5024` |
