# INK-07 Het overzicht Inkoop

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van inkoopfacturen met tegels (Openstaand, Vervallen, Klaar om te betalen), filters op status, per rij de
  leverancier, status, bedrag, vervaldatum, betaalwijze, project, Exact-stand, het IBAN in beeld en de knoppen.
- **Stand in v1:** aan. In Command (`#inkoop`) en op `/sales#inkoop`; op het portaal stuurt Command `#inkoop` door naar
  `/sales#inkoop` (`app.js:114-118`, `app.js:389-390`).
- **Wie:** `factuur.lezen`; de knoppen en de selectie alleen met `factuur.betaling` (veld `schrijven`, `inkoop/inkoop.mjs:252`,
  `sales/schermen.js:1732`).
- **Schermen:** Geld › Inkoop (`toonInkoop`, `sales/schermen.js:1701-1826`), als tab van Geld (`geldTabs`, `sales/schermen.js:995-998`);
  menu-item Inkoop in Command (`app.js:560`); scherm geregistreerd in `app.js:368` en `sales/sales.js:148`.
- **Routes, functie of taak:** `GET /api/inkoop` (`inkoop/inkoop.mjs:245-253`); `leesRijen` (`inkoop/inkoop.mjs:23-35`).
- **Regels:**
  - Geen schaduwrijen; hooguit 500 rijen, waarbij de grens eerst de oudste betaalde rijen afkapt (`inkoop/inkoop.mjs:24`,
    `inkoop/inkoop.mjs:33-34`).
  - Per rij: de laatste Exact-poging uit `inkoop_exact`, het bekende IBAN van de leverancier, de vlag `dubbel` en `klaar`
    (INK-11) (`inkoop/inkoop.mjs:27-31`, `inkoop/inkoop.mjs:247`).
  - Klant via het project, anders de klant op de rij (`inkoop/inkoop.mjs:32`).
  - Verder in het antwoord: `laatste` (de vorige labelronde), `betalen` (INK-14), `exact` (aan en of er een adres is) en de
    projecten: actief of al gebruikt op een inkoopfactuur, hooguit 1000 (`inkoop/inkoop.mjs:248-252`).
  - Openstaand telt niet betaald, geen creditnota en geen `geen_factuur`; Vervallen is daarvan wat over de vervaldatum is; Klaar om
    te betalen is niet betaald met `klaar` leeg (`sales/schermen.js:1704-1706`). De bedragen telt het scherm zelf op
    (`sales/schermen.js:1705`).
  - Filters Open, Nieuw, Gecontroleerd, Betaald, Alle; begin Open; binnen een status gesorteerd op vervaldatum, dan ontvangst
    (`sales/schermen.js:1708-1710`, `sales/schermen.js:1820-1823`).
  - Tags per rij: status, Creditnota, de tweede entiteit, Vervallen, Exact-stand (`sales/schermen.js:1736-1739`,
    `sales/schermen.js:1635-1636`).
  - Het IBAN in groepjes van vier met de bank uit de bankcode en een stand (bevestigd, nieuw, wijkt af, klopt niet); bij afwijken het
    bekende IBAN eronder met de verschillende groepjes gemarkeerd. Alleen weergave; de keuring blijft op de server
    (`sales/schermen.js:1589-1618`).
  - Knop Mail: naar het gesprek in DZT Mail als er een lokaal gesprek is, anders naar Gmail (`sales/schermen.js:1747-1748`).
  - De lege lijst zegt dat facturen uit het Gmail-label komen zodra de sleutel `inkoopfactuur` op aan staat (`sales/schermen.js:1824`).
- **Gegevens:** leest `inkoopfactuur`, `inkoop_exact`, `inkoop_leverancier`, `project`, `klant`, `instelling`.
- **Toets:** `inkoop/toets.mjs:171-186` (schaduw niet te zien), `inkoop/toets.mjs:204-221`; `portaal/toets.mjs:31` en
  `orders/toets.mjs:332` (de route in de sloten). Het scherm zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/inkoop'` | `inkoop/inkoop.mjs:245` |
| `leesRijen` | `inkoop/inkoop.mjs:23` |
| `toonInkoop` | `sales/schermen.js:1701` |
| `ibanBlok`, `ibanStand` | `sales/schermen.js:1600-1618` |
| `geldTabs` | `sales/schermen.js:995` |
