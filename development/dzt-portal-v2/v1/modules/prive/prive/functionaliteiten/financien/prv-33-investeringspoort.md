# PRV-33 Financiën: de investeringspoort afvinken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van vier voorwaarden die de eigenaar zelf afvinkt; één voorwaarde volgt uit een getal dat de eigenaar met plus en min
  zet, één telt alleen als de bankimport recent is. De teksten van de voorwaarden zijn niet overgenomen.
- **Stand in v1:** achter de flag `cc.financien` (true, `migraties/941-financien.sql:87`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#financien`, de kaart Investeringspoort (`financien/scherm.js:183-193`); de bronregel noemt een persoon
  (`financien/scherm.js:184`, namen niet overgenomen).
- **Routes, functie of taak:** `POST /api/financien` met `{ poort: { sleutel, af } }` (`financien/routes.mjs:156-161`); het getal via
  `{ instelling: { neryx_partijen } }` (PRV-31, `financien/scherm.js:190-191`); de stand in `maakStand` (`financien/kern.mjs:229-236`).
- **Regels:**
  - De sleutels staan vast in `POORT` (`financien/kern.mjs:18-23`); precies `sleutel` en `af` (`financien/routes.mjs:157`).
  - Eén sleutel gaat niet via `poort` maar via het aantal; die is af bij een vaste ondergrens (`financien/routes.mjs:157`,
    `financien/kern.mjs:232-233`).
  - Eén sleutel telt alleen als de laatste bankimport minder dan zeven dagen oud is én de eigenaar die afvinkte; zonder recente import
    is er geen knop (`financien/kern.mjs:230`, `financien/kern.mjs:234-235`, `financien/scherm.js:186-187`).
  - Audit `financien.poort` met sleutel en stand (`financien/routes.mjs:159`).
- **Gegevens:** schrijft `finance.poort`; leest `finance.instelling`, `bank_import`.
- **Toets:** `financien/toets.mjs:261`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `if (b.poort)` | `financien/routes.mjs:156` |
| `POORT`, de poort in `maakStand` | `financien/kern.mjs:18`, `financien/kern.mjs:231` |
| kaart Investeringspoort | `financien/scherm.js:184` |
