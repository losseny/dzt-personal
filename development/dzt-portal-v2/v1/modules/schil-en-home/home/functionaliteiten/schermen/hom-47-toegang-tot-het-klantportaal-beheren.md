# HOM-47 Toegang tot het klantportaal beheren vanuit Instellingen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De eigenaar geeft iemand toegang tot het klantportaal voor één klant, stuurt een uitnodiging per mail en trekt toegang in.
- **Stand in v1:** aan (`portaal/portaal.js:1903-1932`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:1902`).
- **Schermen:** `/#instellingen`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/klanttoegang`, `POST /api/klanttoegang`, `POST /api/klanttoegang/:id/uitnodigingmail`, `POST /api/klanttoegang/:id/intrekken`, `GET /api/klanten` (`portaal/portaal.js:1907`, `portaal/portaal.js:1913`, `portaal/portaal.js:1917`, `portaal/portaal.js:1920`, `portaal/portaal.js:1927`).
- **Regels:** Toegang geven verstuurt niets; uitnodigen is een eigen klik met een bevestiging (`portaal/portaal.js:1912`, `portaal/portaal.js:1928-1929`). Intrekken vraagt een bevestiging (`portaal/portaal.js:1916`). De klantkeuze toont alleen actieve klanten (`portaal/portaal.js:1920`). Het antwoord van de uitnodiging zegt of er echt verstuurd is (`portaal/portaal.js:1913`).
- **Gegevens:** Leest en schrijft via de module Klantportaal.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het deel in `instellingenScherm` | `portaal/portaal.js:1903-1932` |
