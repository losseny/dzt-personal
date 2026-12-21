# VND-25 Je dag uit code: Let op, Misschien vergeten en de zin

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een samenvatting van de dag in hooguit drie zinnen, Let op (geen reistijd, dubbel geboekt, een klant met open zaken, wat bij Chief voorgaat), Misschien vergeten (mail waarop al dagen antwoord uitblijft, wat bij Chief daarna komt) en de lijst Je wacht op. Een model mag de zin in de toon van Chief herschrijven; de code keurt die.
- **Stand in v1:** aan; puur, zonder database of model (`vandaag/dag.mjs:1-11`). Het wordt gebruikt in de opener van het Kantoor (module kantoor-motor, `vandaag/dag.mjs:93-96`).
- **Wie:** de eigenaar.
- **Schermen:** Je wacht op in Open (`vandaag/open.mjs:606-609`); het oude Vandaag (`app.js:7834`); de opening van Chief.
- **Routes, functie of taak:** `jeDag` (`vandaag/dag.mjs:97`), `zinUitCode` (`vandaag/dag.mjs:159`), `zinPrompt` (`vandaag/dag.mjs:181`), `keurZin` (`vandaag/dag.mjs:201`); geen eigen route.
- **Regels:**
  - Let op hooguit `MAX_LETOP` = 4, Misschien vergeten hooguit `MAX_VERGETEN` = 6 (`vandaag/dag.mjs:20`).
  - Geen reistijd: een afspraak op locatie zonder reisblok en niet op dezelfde plek als de vorige; binnen een uur na de vorige afspraak met het aantal minuten (`vandaag/dag.mjs:54-63`, `vandaag/dag.mjs:25`). Morgen alleen de eerste, pas vanaf 15:00 (`vandaag/dag.mjs:49-57`).
  - Dubbel geboekt vanaf 5 minuten overlap (`vandaag/dag.mjs:23`, `vandaag/dag.mjs:64-73`).
  - Klant met open zaken via de deelnemers, nooit op naam, nooit bedragen (`vandaag/dag.mjs:76-88`).
  - Wachten vanaf `WACHT_WERKDAGEN` = 3 werkdagen (`vandaag/dag.mjs:23`, `vandaag/dag.mjs:110`).
  - Een bron die niet gelezen is, staat in `niet`; dan nooit "niets bijzonders" (`vandaag/dag.mjs:129-131`, `vandaag/dag.mjs:163`).
  - Privé en privé-sport (`PRIVESPORT`) vallen weg (`vandaag/dag.mjs:34`, `vandaag/dag.mjs:41`).
  - Het model ziet alleen de feiten, zonder adres, mailinhoud of bedragen (`vandaag/dag.mjs:136-147`); de sleutel verandert als de feiten veranderen (`vandaag/dag.mjs:148-150`).
  - De keuring van de modelzin: één alinea, geen opsomming, 20 tot 360 tekens, hooguit drie zinnen, geen bedrag of groet, elke tijd, elk getal en elke naam uit de feiten, geen "rustig" als er iets is (`vandaag/dag.mjs:201-227`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:497`, `vandaag/toets.mjs:561`.
- **Zekerheid:** `[gecontroleerd]`; waar de modelzin wordt aangevraagd, staat buiten de module `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `agendaVan`, `agendaSignalen`, `jeDag` | `vandaag/dag.mjs:37-152` |
| `zinUitCode`, `zinPrompt`, `keurZin`, `PRIVESPORT` | `vandaag/dag.mjs:159-227`, `vandaag/dag.mjs:34` |
