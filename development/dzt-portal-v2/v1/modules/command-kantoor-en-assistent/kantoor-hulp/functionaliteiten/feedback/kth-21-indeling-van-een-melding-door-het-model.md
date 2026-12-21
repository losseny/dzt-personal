# KTH-21 Indeling van een melding door het model

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het opslaan van een melding deelt een model hem in als fout, verbetering, wens of onduidelijk, met een samenvatting en een volgende stap voor de bouwer. Alleen de tekst gaat naar het model, nooit het screenshot.
- **Stand in v1:** aan; geen flag (`kantoor/feedback.mjs:95-102`). Onder de toetsomgeving (`UREN_PG`) roept de route geen model aan en krijgt de melding de code `niet_onder_toets` (`kantoor/feedback.mjs:90`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de indeling schrijft met de context van de melder (`kantoor/feedback.mjs:99`).
- **Schermen:** geen eigen scherm; de indeling staat alleen in het overzicht van de eigenaar (KTH-25). De melder ziet haar niet (`kantoor/feedback.mjs:8`, `kantoor/feedback.mjs:145-153`).
- **Routes, functie of taak:** `deelIn` (`kantoor/feedback.mjs:95-102`), gestart na `POST /api/feedback` (`kantoor/feedback.mjs:254`) en na een verbeterpunt uit de check-in (`kantoor/feedback.mjs:233`); `indeelPrompt` (`kantoor/feedback.mjs:52-60`); `keurIndeling` (`kantoor/feedback.mjs:63-70`). De uitkomst gaat als taak `feedback-indeling` naar Achtergrond (`legVast`, `kantoor/feedback.mjs:98`; soort `ai`, `achtergrond.mjs:48`).
- **Regels:** het model is `vraagClaudeStroom` uit de motor van het Kantoor met een time-out van 120 seconden, zonder gereedschap (`kantoor/feedback.mjs:89-92`, `kantoor/feedback.mjs:4-5`). De prompt bevat alleen scherm, verwacht en gebeurd (`kantoor/feedback.mjs:58`). De keuring wil één JSON-object met een bekende soort en een samenvatting en actie van elk hooguit 400 tekens; anders een code `geen_json`, `soort` of `tekst` (`kantoor/feedback.mjs:63-70`). Een fout van het model wordt een code van hooguit 60 tekens (`kantoor/feedback.mjs:97`). Er is geen tweede poging in deze code.
- **Gegevens:** schrijft `feedback.ai_soort`, `ai_samenvatting`, `ai_actie`, `ai_code`.
- **Toets:** `kantoor/toets-feedback.mjs:43-57`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `deelIn`, `indeelModel` | `kantoor/feedback.mjs:95`, `kantoor/feedback.mjs:89` |
| `indeelPrompt`, `keurIndeling`, `SOORTEN` | `kantoor/feedback.mjs:52`, `kantoor/feedback.mjs:63`, `kantoor/feedback.mjs:20` |
