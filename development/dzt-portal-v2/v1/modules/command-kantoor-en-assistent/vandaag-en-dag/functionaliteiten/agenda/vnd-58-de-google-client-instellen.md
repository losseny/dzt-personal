# VND-58 De Google-client instellen en de oude koppeling

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee opdrachten op de server: de OAuth Web-client eenmalig bewaren (uit de gedownloade JSON of getypt) en de oude agendakoppeling van de eigenaar via de Drive-client.
- **Stand in v1:** aan, alleen vanaf de opdrachtregel (`agenda.mjs:214-265`).
- **Wie:** wie de server beheert.
- **Schermen:** geen.
- **Routes, functie of taak:** `node agenda.mjs --web` (`npm run sleutel:agenda-web`) (`agenda.mjs:214-249`); `node agenda.mjs --aanmelden` (`agenda.mjs:251-265`).
- **Regels:**
  - De drie redirect-URI's worden gecontroleerd; ontbreekt er een, dan een waarschuwing (`agenda.mjs:237-239`).
  - Het secret wordt versleuteld bewaard en nooit getoond; de JSON moet de gebruiker zelf weggooien (`agenda.mjs:220-221`, `agenda.mjs:246-247`).
  - Geen Web-client of geen OAuth-client: niets bewaard (`agenda.mjs:236`, `agenda.mjs:245`).
  - De oude koppeling vraagt eerst de Drive-koppeling (`agenda.mjs:252-253`).
- **Gegevens:** de geheimenopslag (`geheimen.mjs`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `--web`, `--aanmelden` | `agenda.mjs:214-265` |
