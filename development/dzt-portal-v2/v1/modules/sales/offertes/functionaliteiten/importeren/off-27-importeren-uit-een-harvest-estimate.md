# OFF-27 Importeren uit een Harvest-estimate

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een offerte die alleen als estimate in Harvest bestaat, importeren: de gebruiker vult het estimate-nummer in en sleept de PDF.
  Nummer, datum, titel, regels, bedrag, btw en klant komen uit Harvest; de PDF blijft het document.
- **Stand in v1:** aan (`sales.mjs:595-640`, `sales.mjs:661-667`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (zoals OFF-25 en OFF-26).
- **Schermen:** het veld Harvest-estimate in `offerteImportVenster` (`sales/schermen.js:421`, `sales/schermen.js:451`,
  `sales/schermen.js:562-563`).
- **Routes, functie of taak:** `POST /api/offertevoorbeeld` en `POST /api/offerteimport` met `harvest_estimate`; `uitEstimate`
  (`sales.mjs:603`); Harvest alleen lezen via `leesEstimates` en `vanEstimate` uit `po/po.mjs` (`sales.mjs:30`).
- **Regels:** het nummer alleen cijfers, tot negen (`sales.mjs:605`). De server wacht hooguit 20 seconden op Harvest, anders 503 en er is niets
  geïmporteerd (`sales.mjs:596`, `sales.mjs:607-608`). Precies één estimate met dat nummer (404 of 409) (`sales.mjs:609-611`); niet afgewezen,
  in euro en met een datum (`sales.mjs:613-615`). Regelbedragen in hele centen; klopt de som niet met het totaal exclusief btw, dan één regel
  met het totaal en een let-op (`sales.mjs:617-625`). Alleen de eerste btw wordt gelezen (`sales.mjs:626-628`). Staat het nummer niet in de
  tekst van de PDF, of is de tekst niet te lezen, dan een let-op (`sales.mjs:629-631`). De klant alleen als precies één actieve klant dit
  `harvest_id` heeft (`sales.mjs:632`, `sales.mjs:638`). Geldig tot is dertig dagen na de datum (`sales.mjs:633-634`). Het nummer wordt
  `EST-<nummer>` en ligt vast (`sales.mjs:635`, `sales.mjs:761`). Een estimate die al geïmporteerd is, is altijd een fout
  (`sales.mjs:664-667`, `migraties/1158-offerte-harvest-estimate.sql:4`). Bij automatisch geen kans (`sales.mjs:732-733`).
- **Gegevens:** schrijft `offerte.harvest_estimate_id`; leest `klant.harvest_id`; extern: Harvest (alleen lezen).
- **Toets:** `toets-offerteimport.mjs:525`.
- **Zekerheid:** `[gecontroleerd]`; `leesEstimates` en `vanEstimate` in `po/po.mjs` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitEstimate`, `ESTIMATE_WACHT_MS`, `estimateBestaat` | `sales.mjs:603`, `sales.mjs:596`, `sales.mjs:664` |
| `leesEstimates`, `vanEstimate`, `pdfTekst` (andere module) | `po/po.mjs`, `sales.mjs:30` |
