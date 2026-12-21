# HAR-19 Het blok Overstap in Instellingen met meteen invullen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan Instellingen › Accounts & bedrijf in Command staat een uitklapblok met de stand van de overstapcheck. Bij een open punt met `bewerk` kan de gebruiker een factuuradres, een btw-nummer of een verkooptarief meteen invullen zonder door Beheer te klikken.
- **Stand in v1:** aan; geen flag (`app.js:2900`).
- **Wie:** het blok alleen met `beheer.accounts` (`app.js:2900`). Invullen van adres en btw-nummer met `beheer.stamdata`, van een tarief met `tarief.schrijven` (`app.js:2546-2552`, `app.js:2556`).
- **Schermen:** Command, `#instellingen/accounts` (`app.js:3127`); het oude adres `#beheer` stuurt daarheen door (`app.js:386-388`).
- **Routes, functie of taak:** `overstapSectie` (`app.js:2530-2542`) leest `GET /api/overstap`; `overstapInvullen` (`app.js:2554-2567`) schrijft via `PUT /api/klanten/:id` en `POST /api/tarieven` (`app.js:2547`, `app.js:2549`, `app.js:2552`), routes van de modules `klanten` en `uren`.
- **Regels:** het blok is rood en open als de check niet klaar is, anders groen en dicht (`app.js:2534`). De kop noemt het aantal blokkerende punten en het aantal open punten (`app.js:2533`, `app.js:2535-2536`). Elk punt krijgt het label klaar, blokkeert of advies (`app.js:2538`). Bij een open punt met `bewerk` en het juiste recht verschijnt per klant of project een veld met Opslaan; anders de voorbeelden met "en nog N" (`app.js:2540-2541`). Een leeg veld geeft "vul eerst iets in" (`app.js:2561`). Na opslaan wordt de rij vervangen door een melding (`app.js:2562`). Een tarief moet een bedrag boven nul zijn en krijgt `geldig_vanaf` 1 januari 2026 en een nieuwe Idempotency-Key (`app.js:2551-2552`). Het blok wordt het eerste deel van Accounts (`app.js:2900`); de balk van Instellingen wordt daarna weer bovenaan gezet (`app.js:3141-3143`).
- **Gegevens:** via andere routes: `klant`, `tarief`.
- **Toets:** het scherm zelf: geen toets gevonden; de routes erachter in `toets.mjs:2690-2695`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overstapSectie`, `OVERSTAP_INVUL`, `overstapInvullen` | `app.js:2531`, `app.js:2545`, `app.js:2554` |
| De plek in `toonBeheer` | `app.js:2900` |
