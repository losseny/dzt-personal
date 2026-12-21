# SRV-40 Een klantnaam in een tekst vinden

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een functie die de eerste klantnaam teruggeeft die als heel woord in een tekst staat.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `klantInTekst(c, tekst)` (`hulp.mjs:22-30`). Gebruikt in `releases/releases.mjs`, `care/rapport.mjs`, `scherm/routes.mjs` en `learning/kennis.mjs` (zoeken op de naam; de plekken zelf zijn niet gelezen).
- **Regels:**
  - Alleen namen van vier tekens of meer (`hulp.mjs:28`).
  - SQL kiest de namen die als tekst voorkomen, de langste eerst; daarna toetst de code met een patroon of de naam als heel woord staat, zonder onderscheid in hoofdletters (`hulp.mjs:28-29`).
  - Geen treffer geeft `null` (`hulp.mjs:29`).
- **Gegevens:** leest `klant`.
- **Toets:** `releases/toets.mjs` gebruikt de functie (zoeken op de naam; niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de functie.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantInTekst` | `hulp.mjs:26` |
