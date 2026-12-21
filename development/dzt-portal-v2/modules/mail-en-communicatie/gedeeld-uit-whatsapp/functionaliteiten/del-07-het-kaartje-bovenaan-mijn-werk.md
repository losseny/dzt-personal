# DEL-07 Het kaartje bovenaan Mijn werk

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zolang er open berichten zijn, staat bovenaan Mijn werk een kaartje "Gedeeld uit WhatsApp (<aantal>) · voorstellen voor een ticket" dat naar `#gedeeld` gaat.
- **Stand in v1:** aan; geen flag in de code (`werk/scherm.js:929-933`). `[gecontroleerd]`.
- **Wie:** de app vraagt het op voor wie `werk.gebruiken` heeft (`werk/scherm.js:930`, `werk/scherm.js:5031`); alleen voor de eigenaar geeft de route iets terug. Bij een fout (ook 404) is er geen kaartje (`werk/scherm.js:931`).
- **Schermen:** Werk, Mijn werk (`werk/scherm.js:415`, `werk/scherm.js:421`).
- **Routes, functie of taak:** `GET /api/gedeeld` (`deel/routes.mjs:88-95`, alleen het aantal open berichten); `gedeeldRegel` (`werk/scherm.js:929-933`).
- **Regels:** het aantal is de lengte van `open`, dus ook berichten op `wacht`, `bezig` of `fout` (`werk/scherm.js:931`, `deel/routes.mjs:77`). Zonder open berichten geen kaartje (`werk/scherm.js:932`). Het kaartje staat na de timer en vóór het seizoen en Update gevraagd (`werk/scherm.js:421`).
- **Gegevens:** leest `deelbericht` (via de route).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gedeeldRegel` | `werk/scherm.js:929` |
| De plek in Mijn werk | `werk/scherm.js:415`, `werk/scherm.js:421` |
