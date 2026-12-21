# BNK-16 De afschriftperiode en de begindag

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** AMEX rekent per afschriftperiode, niet per kalendermaand. Standaard loopt een periode van de 28e tot en met de 27e en heet hij naar de maand waarin hij eindigt. De eigenaar kan de begindag zetten.
- **Stand in v1:** aan (`amex/amex.mjs:37-48`, `amex/amex.mjs:321`, `amex/amex.mjs:517-523`).
- **Wie:** alleen de eigenaar (`amex/amex.mjs:361`).
- **Schermen:** AMEX, knop Periode met een venster (`sales/schermen.js:1123-1128`, `sales/schermen.js:1216`).
- **Routes, functie of taak:** `periode`, `periodeVan`, `begindagVan` (`amex/amex.mjs:37`, `amex/amex.mjs:45`, `amex/amex.mjs:321`); `POST /api/amexinstelling` met `begindag` (`amex/amex.mjs:515-523`).
- **Regels:**
  - De begindag staat in `instelling` `amex_periode` en is 1 tot en met 28; anders 28 (`amex/amex.mjs:33`, `amex/amex.mjs:321`). 1 is de kalendermaand (`amex/amex.mjs:39`).
  - `maand=2026-10` is bij begindag 28 de periode van 28 september tot en met 27 oktober (`amex/amex.mjs:3-5`, `amex/amex.mjs:40`). Een datum vanaf de begindag hoort bij de volgende maand (`amex/amex.mjs:47`).
  - De begindag wijzigen kan niet zolang er een periode op vergoed staat (409, `amex/amex.mjs:519`).
  - Audit `amex.begindag` (`amex/amex.mjs:521`).
- **Gegevens:** leest en schrijft `instelling` (`amex_periode`); leest `amex_vergoeding`.
- **Toets:** `amex/toets.mjs:32`, `amex/toets.mjs:165`, `amex/toets.mjs:194`, `amex/toets.mjs:205`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `periode`, `periodeVan`, `begindagVan` | `amex/amex.mjs:37`, `amex/amex.mjs:45`, `amex/amex.mjs:321` |
| `'POST /api/amexinstelling'` | `amex/amex.mjs:515` |
