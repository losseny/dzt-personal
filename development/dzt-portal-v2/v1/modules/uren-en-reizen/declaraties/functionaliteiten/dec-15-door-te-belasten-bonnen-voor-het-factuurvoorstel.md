# DEC-15 Door te belasten bonnen voor het factuurvoorstel

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** deze module levert de lijst van bonnen die op een factuur aan de klant kunnen en de rekenregel voor het bedrag. De module Facturen zet ze in het factuurvoorstel.
- **Stand in v1:** aan; geen flag; geen scherm in deze module.
- **Wie:** geen eigen controle; de aanroeper (module Facturen) keurt.
- **Schermen:** geen scherm; het factuurvoorstel hoort bij de module Facturen.
- **Routes, functie of taak:** `openBonnen` (`declaraties.mjs:47-55`) en `doorbelastBedrag` (`declaraties.mjs:41`); gebruikt in `facturen.mjs:244-248` en `facturen.mjs:348-372`.
- **Regels:**
  - Geen concept; het project is factureerbaar met facturatiemodel `nacalculatie` of `care`; datum tot en met `tot`; eventueel één project (`declaraties.mjs:50`).
  - Afgewezen bonnen tellen niet (`declaraties.mjs:51`).
  - Een project met een reisbudget levert geen bonnen op: die gaan van het budget af (`declaraties.mjs:52`).
  - Alleen uit een goedgekeurde week (`declaraties.mjs:53`).
  - Nog niet op een niet-vrijgegeven factuurregel (`declaraties.mjs:54`); de database staat één zo'n regel per bon toe (`migraties/025-bonnen-doorbelasten.sql:8`).
  - De betaalwijze speelt geen rol: ook met Amex of zakelijk betaalde bonnen staan in de lijst (`declaraties.mjs:47-55`).
  - Bedrag: (bedrag min btw) maal (1 plus opslag), afgerond op hele centen (`declaraties.mjs:41`). Een bon zonder btw-bedrag telt de module Facturen als zonder btw (`facturen.mjs:248`).
- **Gegevens:** leest `declaratie`, `project`, `klant`, `gebruiker`, `uur_week`, `factuur_regel`.
- **Toets:** `toets.mjs:2221-2229` (doorbelasten via het factuurvoorstel); `reiskosten-toets.mjs:132-133` (reisbudget).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openBonnen` | `declaraties.mjs:47` |
| `doorbelastBedrag` | `declaraties.mjs:41` |
| Gebruik in Facturen | `facturen.mjs:17`, `facturen.mjs:245`, `facturen.mjs:348`, `facturen.mjs:371` |
