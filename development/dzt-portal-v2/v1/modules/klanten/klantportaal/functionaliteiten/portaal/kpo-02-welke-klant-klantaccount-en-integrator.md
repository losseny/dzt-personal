# KPO-02 Welke klant: het klantaccount en de integrator met eindklanten

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een klantaccount ziet de klant(en) waartoe het toegang heeft, plus de klanten die via een van die klanten lopen (eindklanten van een integrator, één laag). Met meer dan één klant staat er een keuzelijst in het menu en op Overview een paneel Your customers met per eindklant het aantal open tickets en storingen.
- **Stand in v1:** achter de flag `klantportaal` (`klantportaal/routes.mjs:228`).
- **Wie:** rol `klant` met een rij in `klant_toegang`.
- **Schermen:** `/mijn`: keuzelijst in het menu (`klantportaal/scherm.js:83-86`), paneel Your customers (`klantportaal/scherm.js:241-247`); wisselen zet `?klant=<id>` in het adres (`klantportaal/scherm.js:240`).
- **Routes, functie of taak:** `klantVan` en `klantenVan` in elke route van `klantportaal/routes.mjs` (`klantportaal/routes.mjs:221-243`); de tellingen in `GET /api/mijn` (`klantportaal/routes.mjs:373-378`).
- **Regels:** zonder `?klant` kiest de server de eerste klant uit de lijst: eigen klanten eerst, dan op naam (`klantportaal/routes.mjs:223-224`, `klantportaal/routes.mjs:240`). Een klant buiten de lijst geeft 404, net als geen toegang (`klantportaal/routes.mjs:237-241`). Het paneel Your customers staat alleen bij de integrator zelf, niet bij een eindklant (`klantportaal/scherm.js:243`). Storingen tellen alleen apparaten met een storing en een melding in de laatste 24 uur (`klantportaal/routes.mjs:376`).
- **Gegevens:** leest `klant_toegang`, `klant` (`via_klant_id`), `werkitem`, `apparaat`.
- **Toets:** `klantportaal/toets.mjs:154`; de integrator met eindklant: geen eigen kop gevonden in `klantportaal/toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantenVan`, `klantVan` | `klantportaal/routes.mjs:221`, `klantportaal/routes.mjs:227` |
| `wissel`, `klantenBlok` | `klantportaal/scherm.js:240`, `klantportaal/scherm.js:241` |
