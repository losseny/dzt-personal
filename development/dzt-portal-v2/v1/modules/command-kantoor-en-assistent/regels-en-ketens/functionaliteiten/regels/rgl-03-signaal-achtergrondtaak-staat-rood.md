# RGL-03 Signaal: een achtergrondtaak staat rood

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een actieve achtergrondtaak met het oordeel `rood` wordt een signaal op Open: hij hangt, gaf een fout na het laatste succes of draait niet meer. Mag urgent (melding).
- **Stand in v1:** aan; regel `achtergrond-rood` met stand `aan` en `dan` voorstel en melding (`regels/werkstromen.json:2-8`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar (RGL-12).
- **Schermen:** Open, groep Signalen; de link is `#instellingen/achtergrond` (`regels/kern.mjs:39`).
- **Routes, functie of taak:** trigger `achtergrond_rood` (`regels/kern.mjs:30-40`), bron `taken` = `achtergrond.lijst()` (`server.mjs:2287`).
- **Regels:**
  - Velden `behalve_fout`, `behalve_taak`, `fout_behalve_soort`: lijsten van tekst van hooguit 60 tekens (`regels/kern.mjs:20`, `regels/kern.mjs:31`).
  - Treffer: `actief` en `oordeel === 'rood'`, niet in de uitzonderingen; een fout van een taak van een uitgezonderde soort met `modelfout` telt niet (`regels/kern.mjs:33-34`).
  - De ingestelde regel sluit de fouten `geen_toestel` en `budget_op` uit en laat modelfouten van AI-taken aan RGL-04 (`regels/werkstromen.json:6`).
  - Sleutel `taak:<naam>` (hooguit 120 tekens); de zin noemt hangen, de fout met tijd of de laatste ronde (`regels/kern.mjs:35-38`).
- **Gegevens:** geen tabel; leest het achtergrondregister in het geheugen.
- **Toets:** `regels/toets.mjs:37-47`, `regels/toets.mjs:94`, `regels/toets.mjs:324`.
- **Zekerheid:** `[gecontroleerd]`. Hoe het oordeel `rood` ontstaat staat in `achtergrond.mjs` (module Platform) en is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.achtergrond_rood` | `regels/kern.mjs:30` |
