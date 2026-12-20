# ACH-09 Modelaanroepen en tokens per taak tellen

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke plek die de CLI van het model start, meldt de aanroep. Binnen een ronde telt hij bij die taak, per kalenderdag in `Europe/Amsterdam`, over de laatste 7 kalenderdagen. Tokens tellen alleen mee als de CLI ze teruggaf.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** de kolom Modelaanroepen en het cijfer Modelaanroepen in ACH-13 (`app.js:3209-3214`, `app.js:3236`).
- **Routes, functie of taak:** geen route; `telModel(model, filter)` (`achtergrond.mjs:102-116`), `tokensVan` (`achtergrond.mjs:79-80`), `zesDagenVoor` (`achtergrond.mjs:90`). Aanroepen: `mail/weging.mjs:92`, `kantoor/motor.mjs:87`, `kantoor/motor.mjs:161`, `learning/kennis-aanpassen.mjs:108`, `dag/lijst.mjs:116`, `ai-route.mjs:147`.
- **Regels:**
  - Welke ronde loopt, komt uit een `AsyncLocalStorage` die `ronde` vult; ook werk dat de ronde los laat lopen valt eronder (`achtergrond.mjs:88`, `achtergrond.mjs:155`).
  - Buiten een ronde wordt niets bij een taak geteld; de aanroep heet dan `klik` in de meetregel van ACH-10 (`achtergrond.mjs:104-105`).
  - Binnen een ronde gaat `aanroepen` van de dag één omhoog en ook de teller van de ronde die ACH-03 gebruikt (`achtergrond.mjs:106-108`).
  - Dagen ouder dan zes dagen voor vandaag worden weggehaald (`achtergrond.mjs:109`).
  - `telModel` geeft een functie terug voor het `usage`-blok: de som van `input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens` en `output_tokens` komt bij `tokens` en `gemeten` gaat één omhoog, alleen als die som niet nul is (`achtergrond.mjs:79-80`, `achtergrond.mjs:111-115`).
  - Er wordt geen bedrag bij de taak bewaard (`achtergrond.mjs:83-86`).
  - De toets leest alle `.mjs`-bestanden van de repo en eist dat elk bestand dat de CLI start minstens zo vaak `telModel(` bevat als het de CLI start. De lijst van startbestanden staat vast in de toets (`achtergrond.mjs:494-500`).
- **Gegevens:** het veld `model` per taak (per dag `aanroepen`, `tokens`, `gemeten`), bewaard via ACH-06.
- **Toets:** `achtergrond.mjs:459-481`, `achtergrond.mjs:494-500`.
- **Zekerheid:** `[gecontroleerd]`. De startfuncties zelf zijn alleen op de regels met `telModel` gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `telModel`, `tokensVan`, `zesDagenVoor` | `achtergrond.mjs:102`, `achtergrond.mjs:79`, `achtergrond.mjs:90` |
| De toets op de startplekken | `achtergrond.mjs:494-500` |
