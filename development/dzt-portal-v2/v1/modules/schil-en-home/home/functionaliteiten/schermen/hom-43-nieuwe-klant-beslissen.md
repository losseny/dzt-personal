# HOM-43 Nieuwe klant? beslissen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bovenaan Feedback staan signalen van mail of een ticket zonder klant. De eigenaar maakt de klant (direct of via een andere klant, met of zonder project), zegt dat het bij een bestaande klant hoort of zegt nee.
- **Stand in v1:** aan (`portaal/portaal.js:1696-1736`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft.
- **Schermen:** `/#feedback`; op Home één regel in Vandaag te doen (`portaal/portaal.js:394`).
- **Routes, functie of taak:** Geen eigen route. `GET /api/nieuweklant`, `POST /api/nieuweklant`, `POST /api/nieuweklantnee` (`portaal/portaal.js:1582`, `portaal/portaal.js:1713-1718`).
- **Regels:** De naam is verplicht bij Maak klant (`portaal/portaal.js:1712`). Hoort bij staat er alleen als de route een klant noemt die erop lijkt (`portaal/portaal.js:1716`). Een afgehandeld signaal verdwijnt uit de lijst zonder herladen (`portaal/portaal.js:1698`, `portaal/portaal.js:1708`).
- **Gegevens:** Leest en schrijft via een route buiten deze module.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `nkKaart`, `nkBlok` | `portaal/portaal.js:1699`, `portaal/portaal.js:1730` |
