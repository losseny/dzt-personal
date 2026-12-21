# ZOE-01 Zoeken door alle modules

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker typt een zoektekst en krijgt per module het aantal treffers en de eerste treffers terug, elk met een titel, een contextregel en een link. Er is geen aparte indextabel: één route doorzoekt de tabellen van elke module zelf (`zoek/zoek.mjs:5-7`).
- **Stand in v1:** aan. De route staat zonder flag in de routetabel (`server.mjs:1079-1080`). Twee bronnen hangen wel aan een flag, zie [ZOE-03](zoe-03-rechten-per-bron.md).
- **Wie:** elk account behalve de agent en de rollen `partner`, `marketing` en `klant` (`zoek/zoek.mjs:215`). Wat iemand vindt, hangt af van zijn rechten per bron ([ZOE-03](zoe-03-rechten-per-bron.md)).
- **Schermen:** het zoekvenster van Command ([ZOE-09](zoe-09-het-zoekvenster-in-command.md)). Dezelfde route wordt ook gebruikt door het zoekvenster van de schil en het zoekveld van Service; die horen bij andere modules, zie [koppelingen](../../koppelingen.md).
- **Routes, functie of taak:** `GET /api/zoek?q=…&module=…&team=1` (`zoek/zoek.mjs:214`), aangemaakt door `maakZoekRoutes` (`zoek/zoek.mjs:210`) en ingehaakt in `server.mjs:1080`. De route roept `zoek(db, ik, …)` aan (`zoek/zoek.mjs:184-208`).
- **Regels:**
  - De zoektekst is hooguit 100 tekens, anders 400 (`zoek/zoek.mjs:217`).
  - Levert de zoektekst geen geldige zoekvraag op (zie [ZOE-02](zoe-02-de-zoekvraag-woorden-prefix-en-accenten.md)), dan is het antwoord `{ modules: [], totaal: 0 }` (`zoek/zoek.mjs:185-186`).
  - Elke toegestane bron krijgt een eigen query; alle queries lopen tegelijk (`zoek/zoek.mjs:189-192`).
  - Zonder filter levert elke bron hooguit `PER_MODULE` = 6 treffers (`zoek/zoek.mjs:35`, `zoek/zoek.mjs:191`).
  - Het aantal per bron komt uit `count(*) OVER ()` in de eerste rij van de query (`zoek/zoek.mjs:193`); het telt dus alle treffers, ook die niet worden getoond.
  - Een bron zonder treffers staat niet in het antwoord; `totaal` is de som van de aantallen (`zoek/zoek.mjs:206-207`).
  - De contextregel is de lijst uit de query, zonder lege delen, aan elkaar gezet met ` · ` (`zoek/zoek.mjs:194`).
  - Een treffer krijgt `klant_id` en `klant` of `wie` mee als de rij die heeft; dat dient het logo en de foto in de lijst (`zoek/zoek.mjs:195-196`).
  - De route logt niets; de zoektekst komt volgens de kop van het bestand nooit in het log (`zoek/zoek.mjs:23`). Wat de server bij een fout logt, is hier niet nagelezen `[onbekend]`.
- **Gegevens:** leest de tabellen van de bronnen ([ZOE-06](zoe-06-de-bronnen-en-wat-per-bron-gevonden-wordt.md)) en `feature_flag`; schrijft niets.
- **Toets:** `zoek/toets.mjs` (vinden en prefix, groeperen en tellen: regels 79-112).
- **Zekerheid:** `[gecontroleerd]`. Open: wat de server bij een fout van deze route logt.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakZoekRoutes` | `zoek/zoek.mjs:210` |
| `GET /api/zoek` | `zoek/zoek.mjs:214` |
| `zoek` | `zoek/zoek.mjs:184` |
| `PER_MODULE`, `MAX_GEFILTERD`, `PER_MINUUT` | `zoek/zoek.mjs:34-36` |
| Inhaken in de routetabel | `server.mjs:1080` |
