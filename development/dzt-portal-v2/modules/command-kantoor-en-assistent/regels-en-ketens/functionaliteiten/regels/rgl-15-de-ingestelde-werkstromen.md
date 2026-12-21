# RGL-15 De ingestelde werkstromen

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het bestand `regels/werkstromen.json` bevat op het meetpunt tien regels, alle met stand `aan`.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** gelezen door de ronde (RGL-01, RGL-02).
- **Regels:**

| `id` | Trigger en velden | `dan` | Vindplaats |
|---|---|---|---|
| `achtergrond-rood` | `achtergrond_rood`, `behalve_fout` twee codes, `fout_behalve_soort` `ai` | voorstel, melding | `regels/werkstromen.json:2-8` |
| `model-faalt` | `model_faalt`, `rondes` 3, `minuten` 30, vijf taken uitgezonderd | voorstel, melding | `regels/werkstromen.json:9-15` |
| `model-faalt-periode` | `model_faalt`, `rondes` 1, `minuten` 0, alleen die vijf taken | voorstel, melding | `regels/werkstromen.json:16-22` |
| `push-verlopen` | `push_verlopen` | voorstel | `regels/werkstromen.json:23-29` |
| `care-verloopt` | `care_verloopt`, `dagen` 60 | voorstel | `regels/werkstromen.json:30-36` |
| `care-reis` | `care_moment` | voorstel | `regels/werkstromen.json:37-43` |
| `order-blokkade` | `order_blokkade`, `werkdagen` 3 | voorstel | `regels/werkstromen.json:44-50` |
| `pakbon-getekend` | `pakbon_getekend` | voorstel | `regels/werkstromen.json:51-57` |
| `inkoop-verval` | `inkoop_verval`, `dagen` 5 | voorstel | `regels/werkstromen.json:58-64` |
| `licentie-verloopt` | `licentie_verloopt` | voorstel | `regels/werkstromen.json:65-71` |

  - De zin van `push-verlopen` en `pakbon-getekend` noemt een medewerker (`regels/werkstromen.json:25`, `regels/werkstromen.json:53`, namen niet overgenomen).
- **Gegevens:** geen tabel.
- **Toets:** `regels/toets.mjs:272` (de echte werkstromen met een mislukte AI-taak).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het bestand | `regels/werkstromen.json:1-72` |
