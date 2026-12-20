# ACH-12 De stand van mail-weging uit haar stappen

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ronde `mail-weging` bestaat uit zes stappen met elk een eigen stand. Deze functie maakt daar één stand van voor het register.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de uitkomst staat bij de taak `mail-weging` in ACH-13.
- **Routes, functie of taak:** geen route; `wegingStand(r, ...rest)` (`achtergrond.mjs:73-76`), aangeroepen aan het eind van de ronde `mail-weging` (`server.mjs:1915`).
- **Regels:**
  - De stand is de eerste stap met `status` `fout` of met een status die op `NIETS_GELUKT` past (`achtergrond.mjs:74`).
  - `budget_op` telt alleen van de eerste stap (de weging zelf), niet van de andere stappen (`achtergrond.mjs:74`).
  - Is er geen zo'n stap en heeft de eerste stap de status `pauze`, dan wordt de status `model_pauze` (`achtergrond.mjs:75`).
- **Gegevens:** geen.
- **Toets:** `achtergrond.mjs:357-358`, `achtergrond.mjs:402-407`.
- **Zekerheid:** `[gecontroleerd]`. De stappen zelf horen bij de modules van mail.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wegingStand` | `achtergrond.mjs:73` |
| De ronde `mail-weging` | `server.mjs:1896-1916` |
