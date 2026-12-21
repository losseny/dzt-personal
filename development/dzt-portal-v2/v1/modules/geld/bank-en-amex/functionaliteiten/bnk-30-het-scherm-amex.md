# BNK-30 Het scherm AMEX

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de tab AMEX onder Geld: alle perioden op een rij, één periode met haar regels, totalen en knoppen om in te lezen, in te delen, voorstellen te vragen, het overzicht te maken en de vergoeding af te handelen.
- **Stand in v1:** aan (`sales/schermen.js:1074-1077`, `sales/schermen.js:1114-1231`).
- **Wie:** de tab staat er met `geld.lezen` (`sales/schermen.js:997`); zonder dat recht gaat het scherm naar `#facturen` (`sales/schermen.js:1075`). De routes geven ieder ander dan de eigenaar 404; dan blijft de kaart leeg (`sales/schermen.js:1118`, commentaar `sales/schermen.js:1112`).
- **Schermen:** `/sales#amex` (`sales/sales.js:148`, `sales/sales.js:155`).
- **Routes, functie of taak:** `toonAmex`, `amexMaandKaart` (`sales/schermen.js:1074`, `sales/schermen.js:1114`). Gebruikt `GET /api/amexmaand`, `GET /api/amexperioden`, `POST /api/amexinstelling`, `POST /api/amexindelen`, `POST /api/amexvoorstelnee`, `POST /api/amexvoorstel`, `POST /api/amexinvoer`, `POST /api/amexvergoeding`, `POST /api/amexfleur`, `GET /api/amexoverzicht` en `GET /api/amexbetaling`.
- **Regels:**
  - Bovenaan de tabel AMEX per periode (`sales/schermen.js:1206-1215`); daaronder de gekozen periode met een keuzelijst van perioden, de knop Periode, de knop Voorstel, het invoerveld en bijgewerkt tot (`sales/schermen.js:1216-1217`).
  - Totalen: wat DZT overmaakt (zakelijk), privé en totaal kaart, met een waarschuwing als er nog in te delen is (`sales/schermen.js:1218-1219`).
  - Regels: eerst wat nog open is, dan de ingedeelde (`sales/schermen.js:1220`). Per regel datum, omschrijving, voorstel of indeling, bedrag, soort met de bron als titel en de knoppen (`sales/schermen.js:1161-1170`).
  - Onderaan: bij een vergoede periode de datum, het bedrag en Ongedaan plus het overzicht; bij een periode die af is het overzicht, de knop naar Drive, het betaalbestand, de eigen rekening en Zet op vergoed (`sales/schermen.js:1221-1227`).
  - Elk verzoek dat iets wijzigt stuurt een eigen sleutel (`nieuweSleutel()`) voor de Idempotency-Key mee (bijvoorbeeld `sales/schermen.js:1140`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]` op de code; het scherm is niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonAmex`, `amexMaandKaart` | `sales/schermen.js:1074`, `sales/schermen.js:1114` |
