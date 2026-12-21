# PRV-34 Financiën: terugkerende posten markeren

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server herkent terugkerende kosten en omzet zelf; de eigenaar kan een post met de hand als terugkerend of als niet
  terugkerend markeren, of de markering weghalen. De markering gaat boven de herkenning.
- **Stand in v1:** achter de flag `cc.financien` (true, `migraties/941-financien.sql:87`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#financien`, kaart Uitgaven: Niet terugkerend bij een herkende post, Terugkerend in de top tien
  (`financien/scherm.js:131-139`).
- **Routes, functie of taak:** `POST /api/financien` met `{ terugkerend: { sleutel, aan } }` (`financien/routes.mjs:162-166`);
  `herkenTerugkerend` (`financien/kern.mjs:66-86`).
- **Regels:**
  - Sleutel `iban:`, `naam:` of `klant:` gevolgd door 1 tot 200 tekens; `aan` is `true`, `false` of `null` (weghalen)
    (`financien/routes.mjs:162-164`).
  - Herkenning: minstens drie keer, een vaste afstand per maand of kwartaal en bedragen dicht bij de mediaan; nog lopend als de laatste
    keer niet te lang geleden is (`financien/kern.mjs:60-64`, `financien/kern.mjs:74-81`).
  - `aan: false` sluit de post uit; `aan: true` zonder patroon telt als maandelijks met de mediaan (`financien/kern.mjs:71`,
    `financien/kern.mjs:81-83`).
  - Audit `financien.terugkerend` met alleen de stand (`financien/routes.mjs:165`).
- **Gegevens:** schrijft `finance.terugkerend`.
- **Toets:** `financien/toets.mjs:34`, `financien/toets.mjs:261`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| terugkerend in de POST | `financien/routes.mjs:162` |
| `herkenTerugkerend` | `financien/kern.mjs:66` |
| `markeer` | `financien/scherm.js:131` |
