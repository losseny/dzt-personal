# ACH-03 Uitkomst, reeks en modelfout per ronde

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per taak houdt het register de uitkomst van de laatste ronde bij (`ok`, `pauze`, `budget_op` of `fout`), het aantal mislukte rondes op rij (`reeks`) met het begin ervan (`reeks_sinds`) en of de fout over het model ging (`modelfout`).
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de velden staan in het antwoord van `GET /api/achtergrond` (ACH-13) en worden gelezen door de triggers `achtergrond_rood` en `model_faalt` (zie [koppelingen](../../koppelingen/andere-modules.md)).
- **Routes, functie of taak:** geen route; `uitkomstVan` (`achtergrond.mjs:61`) en het slot van `ronde` (`achtergrond.mjs:159-186`).
- **Regels:**
  - `pauze` bij de stand `model_pauze` of bij een foutcode die eindigt op `ai_uit`; `budget_op` bij de stand `budget_op`; `fout` bij elke andere fout; anders `ok` (`achtergrond.mjs:55`, `achtergrond.mjs:61`).
  - Een pauze verandert `succes`, `fout` en `fout_op` niet (`achtergrond.mjs:162-163`). Bij `ai_uit` wordt de stand `ai_uit`, ook als de ronde een uitzondering met die code gooide (`achtergrond.mjs:163`, `achtergrond.mjs:167`).
  - Bij `ok`: een regel-taak zet de reeks op 0; een AI-taak alleen als de ronde het model aanriep of de stand `uit` is, anders blijft de reeks staan (`achtergrond.mjs:178-181`).
  - Bij `fout` of `budget_op`: `modelfout` is waar als de taak van de soort `ai` is en de ronde het model aanriep of `budget_op` gaf. De reeks gaat één omhoog bij een regel-taak altijd, bij een AI-taak alleen als het over het model ging (`achtergrond.mjs:182-186`).
  - Of de ronde het model aanriep komt uit de teller `n` van ACH-09 (`achtergrond.mjs:152`, `achtergrond.mjs:178`).
- **Gegevens:** de velden `uitkomst`, `reeks`, `reeks_sinds`, `modelfout` per taak, bewaard via ACH-06.
- **Toets:** `achtergrond.mjs:346-395`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitkomstVan`, `AI_UIT` | `achtergrond.mjs:61`, `achtergrond.mjs:55` |
| Reeks en modelfout | `achtergrond.mjs:178-186` |
| De triggers die dit lezen | `regels/kern.mjs:30-52` |
