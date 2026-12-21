# INK-11 Klaar om te betalen en mogelijk dubbel

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server keurt per factuur of hij in een betaalbatch mag. Zo niet, dan geeft hij de eerste reden waarom niet. Daarbij hoort de
  dubbelcontrole: dezelfde leverancier met hetzelfde factuurnummer op een andere rij.
- **Stand in v1:** aan.
- **Wie:** geen eigen recht; de uitkomst staat in `GET /api/inkoop` (veld `klaar`) en houdt `POST /api/inkoopbatch` tegen.
- **Schermen:** Geld › Inkoop: de tegel Klaar om te betalen, de meldingen (INK-08) en de selectie voor de batch
  (`sales/schermen.js:1706`, `sales/schermen.js:1806`).
- **Routes, functie of taak:** `klaarReden` (`inkoop/batch.mjs:31-40`); de vlag `dubbel` in `leesRijen` (`inkoop/inkoop.mjs:30-31`);
  gebruikt in `GET /api/inkoop` (`inkoop/inkoop.mjs:247`) en `POST /api/inkoopbatch` (`inkoop/inkoop.mjs:349-350`).
- **Regels:** de volgorde van `klaarReden` (`inkoop/batch.mjs:32-38`):
  1. status niet `gecontroleerd`: `niet_gecontroleerd`;
  2. betaalwijze niet `overboeking`: `betaalwijze`;
  3. geen bedrag groter dan nul of geen factuurnummer: `veld_ontbreekt`;
  4. IBAN ongeldig: `iban_ongeldig`;
  5. nog geen bekend IBAN voor de leverancier: `iban_nieuw`;
  6. IBAN anders dan het bekende: `iban_afwijkend`;
  7. mogelijk dubbel: `dubbel`.
  - Dubbel is waar als een andere zichtbare rij hetzelfde factuurnummer en dezelfde sleutel `LEV` heeft; ook een betaalde rij telt mee
    (`inkoop/inkoop.mjs:30-31`). `[gecontroleerd]`
  - Een creditnota volgt dezelfde keuring; het bedrag staat positief op de rij (`inkoop/pdf.mjs:91-93`, `inkoop/inkoop.mjs:296`).
- **Gegevens:** leest `inkoopfactuur`, `inkoop_leverancier`.
- **Toets:** `inkoop/toets.mjs:23-34` (puur), `inkoop/toets.mjs:329-339` (afwijkend, dubbel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klaarReden` | `inkoop/batch.mjs:31` |
| `dubbel` in `leesRijen` | `inkoop/inkoop.mjs:30` |
