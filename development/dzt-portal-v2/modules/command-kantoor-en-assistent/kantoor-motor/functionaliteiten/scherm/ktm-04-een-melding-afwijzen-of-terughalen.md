# KTM-04 Een melding afwijzen of terughalen

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar haalt een melding van een bureau (Afwijzen) en kan hem terughalen. Een mailvraag gaat niet weg met Afwijzen maar met Klaar in DZT Mail.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** de knop Afwijzen of Op Klaar per kaart (`app.js:10398-10400`); de lijst Afgewezen met Terughalen (`app.js:10419-10420`).
- **Routes, functie of taak:** `POST /api/kantoor` met `{afwijzen}` (`kantoor/routes.mjs:548-564`) en `{terughalen}` (`kantoor/routes.mjs:533-538`).
- **Regels:** afwijzen kan alleen op een id die begint met `linear:`, `offerte:`, `factuur:`, `week:` of `keten:` (`magAfwijzen`, `kantoor/kern.mjs:856`). Een `vraag:<gesprek>` gaat naar `POST /api/v1/threads/:id/done` van DZT Mail met de versie van de kaart en een vaste Idempotency-Key per kaart en versie (`kantoor/routes.mjs:550-558`); geeft DZT Mail `done:false`, dan 409 omdat er een nieuwer bericht is (`kantoor/routes.mjs:556-557`). Afwijzen, terughalen, concept en openhouden wissen het geheugen van de mailvragen (`kantoor/routes.mjs:497`). De afgewezen meldingen worden met naam opnieuw opgebouwd uit dezelfde bronnen zonder filter (`kantoor/routes.mjs:66-68`). Audit `kantoor.afgewezen` en `kantoor.teruggehaald`, met alleen de soort als id (`kantoor/routes.mjs:536`, `kantoor/routes.mjs:562`).
- **Gegevens:** schrijft `kantoor_afgewezen`; via DZT Mail de stand van het gesprek.
- **Toets:** `kantoor/toets.mjs:404`, `kantoor/toets.mjs:1509` (Klaar met `done:false`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `magAfwijzen`, tak `afwijzen`, tak `terughalen`, `mailRoep` | `kantoor/kern.mjs:856`, `kantoor/routes.mjs:548`, `kantoor/routes.mjs:533`, `kantoor/kern.mjs:896` |
