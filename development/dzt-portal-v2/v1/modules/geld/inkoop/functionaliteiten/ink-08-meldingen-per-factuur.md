# INK-08 Meldingen per factuur

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder elke rij staat wat de eigenaar nog moet doen: velden aanvullen, het IBAN bevestigen, kiezen op wiens naam, mogelijk
  dubbel, of het label in Gmail weghalen.
- **Stand in v1:** aan.
- **Wie:** wie het overzicht ziet (`factuur.lezen`).
- **Schermen:** Geld › Inkoop, per rij (`sales/schermen.js:1745`).
- **Routes, functie of taak:** `inkoopMeldingen` (`sales/schermen.js:1573-1588`), uit de velden van `GET /api/inkoop`.
- **Regels:**
  - Betaald: alleen de melding dat het label nog aan staat; met `label_vast` de tekst dat het portaal geen inkomend bericht vindt en
    de eigenaar het label zelf moet weghalen (`sales/schermen.js:1574`; `label_vast` is `label_poging_op = 'infinity'`,
    `inkoop/inkoop.mjs:26`).
  - `geen_factuur`: één melding dat het een overzicht of aanmaning is (`sales/schermen.js:1575`).
  - Een andere betaalwijze dan overboeking: geen meldingen (`sales/schermen.js:1576`).
  - Anders, uit `pdf_code` en `klaar`: niet te lezen op wiens naam, meer IBAN's, PDF niet te lezen, betaalwijze ontbreekt, bedrag of
    nummer ontbreekt, IBAN klopt niet of ontbreekt, nieuw IBAN, afwijkend IBAN (met de vraag het telefonisch te controleren),
    mogelijk dubbel (`sales/schermen.js:1577-1587`).
  - Elke melding is alleen tekst; er gaat geen push of mail uit `[gecontroleerd]` (`sales/schermen.js:1573-1588`).
- **Gegevens:** geen eigen; de velden van INK-07.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inkoopMeldingen` | `sales/schermen.js:1573` |
