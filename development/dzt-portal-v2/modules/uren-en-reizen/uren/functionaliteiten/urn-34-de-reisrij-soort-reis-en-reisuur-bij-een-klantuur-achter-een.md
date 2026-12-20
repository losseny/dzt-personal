# URN-34 De reisrij: soort reis en reisuur bij een klantuur (achter een vlag)

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een stuk bij een klant kiest de medewerker de soort reis (heen en terug, alleen heen, vanuit hotel naar huis, vanuit hotel nog een nacht, geen reis). De reistijd wordt een eigen uur op de taak `travel hours` van hetzelfde project, gekoppeld aan het klantuur.
- **Stand in v1:** achter de flag `uren.reisrij`, beginwaarde false (`migraties/1185-reisrij.sql:27`); voor anderen dan de eigenaar ook achter `uren.reisrij.team`, beginwaarde false (`migraties/1185-reisrij.sql:28`). De controle staat op `urenapp/routes.mjs:50`, `urenapp/routes.mjs:58` en `urenapp/routes.mjs:346`; het scherm volgt het antwoord van de server (`urenapp/urenapp.js:729`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** `uur.eigen` en `rit.eigen`; met `uren.reisrij` aan en `uren.reisrij.team` uit alleen de eigenaar (`urenapp/routes.mjs:50`).
- **Schermen:** Uren-app: de rij Reis in het stukvenster en in Klaar (`urenapp/urenapp.js:723-756`, `urenapp/urenapp.js:886-991`, `urenapp/urenapp.js:1378-1407`).
- **Routes, functie of taak:** `GET /api/urenreis?van=` (`urenapp/routes.mjs:342-368`); het schrijven zit in `POST /api/urenstuk` en `POST /api/urenklaar` via `schrijfReis` (`urenapp/routes.mjs:57-71`).
- **Regels:** `schrijfReis`: 403 als de reisrij niet aan staat (`urenapp/routes.mjs:58`); de soort is `retour`, `heen`, `terug`, `hotel` of `geen` (`urenapp/routes.mjs:37`, `urenapp/routes.mjs:59`); de reistijd is 1 tot 1440 minuten of leeg (`urenapp/routes.mjs:60`); geen reis betekent geen reistijd en geen km (`urenapp/routes.mjs:61`, `urenapp/routes.mjs:91`); er moet een rit zijn (`urenapp/routes.mjs:62`); de soort komt op `rit.reis` (`urenapp/routes.mjs:63`); met een reistijd moet het project een actieve taak `travel hours` hebben (`urenapp/routes.mjs:53-54`, `urenapp/routes.mjs:65-66`); het reisuur krijgt de notitie `Reistijd <plek> (<soort>)` en `reis_van` (`urenapp/routes.mjs:67-69`). De leesroute geeft met de vlag uit `aan: false` (`urenapp/routes.mjs:346`) en anders: de ritten met een soort reis rond die week, per project de plek van de laatste rit (nooit een beurs), per plek de km vanuit het hotel en de laatste reistijd per soort (`urenapp/routes.mjs:347-367`). Het scherm stelt de soort, de km per soort en de reistijd voor (`urenapp/logica.js:232-273`); twee of drie cijfers als reistijd zijn minuten (`urenapp/logica.js:278-281`); staat er die dag al een los reisuur, dan stelt het 0 voor (`urenapp/urenapp.js:953-955`); staat er al een reis naar dezelfde plek, dan staat Geen reis voor (`urenapp/urenapp.js:984-985`); gaat een bestaand reisuur bij Opslaan weg, dan staat dat er vooraf bij (`urenapp/urenapp.js:968-973`).
- **Gegevens:** schrijft `rit.reis`, `uur` (met `reis_van`); leest `rit`, `uur`, `taak`, `project_taak`.
- **Toets:** `urenapp/toets.mjs:398-583`.
- **Zekerheid:** `[gecontroleerd]`; de stand van de vlaggen in productie is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijfReis`, `reisAan`, `reisTaak`, `'GET /api/urenreis'`, `UrenLogica.reisOnderweg`, `reisKm`, `reisBasis`, `reisMin`, `reistijd` | `urenapp/routes.mjs:57`, `urenapp/routes.mjs:50`, `urenapp/routes.mjs:53`, `urenapp/routes.mjs:342`, `urenapp/logica.js:232`, `urenapp/logica.js:243`, `urenapp/logica.js:254`, `urenapp/logica.js:265`, `urenapp/logica.js:278` |
