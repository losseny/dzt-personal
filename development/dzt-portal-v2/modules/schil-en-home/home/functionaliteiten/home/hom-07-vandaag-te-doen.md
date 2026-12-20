# HOM-07 Vandaag te doen: één lijst op belang

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén lijst met wat vandaag moet: zaken uit Open, vragen over eigen feedback, feedback van het team, de check-in, nieuw op je naam, tickets op Nu, taken met een deadline, het leren van vandaag, oude deadlines om op te ruimen en de uren die nog ontbreken.
- **Stand in v1:** aan (`portaal/portaal.js:387-439`). `[gecontroleerd]`.
- **Wie:** Iedereen op Home; elk onderdeel volgt het recht van zijn bron (zie Regels).
- **Schermen:** Home, alle skins; in de persoonlijke Home als Overige taken (`portaal/portaal.js:553`, `portaal/portaal.js:569`).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/open?stil&kort=1`, `GET /api/mijnwerk`, `GET /api/inbox`, `GET /api/feedback`, `GET /api/feedback?alle=1`, `GET /api/nieuweklant`, `GET /api/learning?kort=1`, `GET /api/werkprojecten` (`portaal/portaal.js:254-269`).
- **Regels:** De volgorde is vast, zoals de lijst in de code (`portaal/portaal.js:387-412`). In de rustige Home van de eigenaar valt de eerste zaak weg omdat die in de kaart Volgende staat (`portaal/portaal.js:388`). Hooguit vijf nieuwe op je naam, vijf tickets, vijf taken met een deadline van vandaag of eerder en drie leerstukken (`portaal/portaal.js:405-410`). Nieuw op je naam is een ongelezen inboxregel van de soort `taak` die nu nog open op de eigen naam staat en niet al als ticket, Wacht op jou of taak in de lijst staat (`portaal/portaal.js:381-384`). Elke regel krijgt een klasse voor de soort: besluit, team, escalatie of sales, afgeleid uit het label en de tekst (`portaal/portaal.js:89-96`). Staat er een aantal werkdagen in de ondertitel, dan komt er een balk die bij tien werkdagen vol is (`portaal/portaal.js:355-358`). Alleen de eerste vijf regels zijn zichtbaar; de rest zit achter één knop en blijft open bij opnieuw tekenen (`portaal/portaal.js:415-425`, `portaal/portaal.js:218`). In de rustige Home houden hooguit drie regels de rode streep (`portaal/portaal.js:420`). De regel voor uren staat er alleen op maandag tot en met vrijdag (`portaal/portaal.js:412`). Zonder regels: een lege tekst, of voor de eigenaar een verborgen paneel (`portaal/portaal.js:438-439`).
- **Gegevens:** Leest via de genoemde routes; schrijft niets (de knoppen op een regel staan bij HOM-14 tot en met HOM-16).
- **Toets:** `portaal/toets.mjs:485` raakt de volgorde met Wacht op jou; de lijst zelf in een browser: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `regel`, `soortKlas` | `portaal/portaal.js:354`, `portaal/portaal.js:89` |
| `todo` | `portaal/portaal.js:387` |
| `nieuwOpNaam`, `mijnOpen` | `portaal/portaal.js:383`, `portaal/portaal.js:381` |
| `schik`, `TOP`, `open5` | `portaal/portaal.js:416`, `portaal/portaal.js:415`, `portaal/portaal.js:218` |
| `vandaagPan`, `bijVandaag` | `portaal/portaal.js:438`, `portaal/portaal.js:430` |
