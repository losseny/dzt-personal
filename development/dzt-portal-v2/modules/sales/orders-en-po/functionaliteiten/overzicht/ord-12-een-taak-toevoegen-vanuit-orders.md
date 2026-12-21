# ORD-12 Een taak toevoegen vanuit Orders

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een order met project voegt de eigenaar met + Taak een projecttaak toe, zonder fase.
- **Stand in v1:** aan in het scherm (`orders/scherm.js:120`). `[gecontroleerd]`.
- **Wie:** de eigenaar in het scherm Orders; de route zelf hoort bij Werk en keurt zelf de rechten (niet gelezen).
- **Schermen:** het venster Taak in de details, veld Volgende stap (`orders/scherm.js:61-68`, `orders/scherm.js:119-120`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/stappen` met `{ tekst, fase_id: null }` en een Idempotency-Key per venster (`orders/scherm.js:62`, `orders/scherm.js:65`). De route staat in de module van Werk.
- **Regels:** tekst hooguit 500 tekens in het veld (`orders/scherm.js:62`); verder de regels van de route in Werk `[onbekend]` (niet gelezen).
- **Gegevens:** via de route van Werk.
- **Toets:** geen toets gevonden in `orders/toets.mjs` voor deze knop.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de route `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `taakVenster` | `orders/scherm.js:61` |
