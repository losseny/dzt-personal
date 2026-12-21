# KTH-20 De knop Feedback geven van de Uren-app

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de oudere knop Feedback geven in de Uren-app stuurt alleen een module en een tekst. De route maakt daar een gewone melding van, met de module als scherm.
- **Stand in v1:** aan (`kantoor/feedback.mjs:196-199`). `[gecontroleerd]`.
- **Wie:** zoals KTH-19.
- **Schermen:** de Uren-app, het venster Feedback geven met een bedanktoast (`urenapp/urenapp.js:1613`, module uren).
- **Routes, functie of taak:** `POST /api/feedback` met precies de velden `module` en `tekst` (`kantoor/feedback.mjs:197-199`).
- **Regels:** het verzoek telt als oud als het een tekst in `module` heeft, een veld `tekst` en verder niets (`kantoor/feedback.mjs:197`). De route maakt er `soort: 'melding'`, `scherm = module` en `gebeurd = tekst` van, met een nieuwe willekeurige `uuid` per verzoek (`kantoor/feedback.mjs:198-199`). Daarna gelden de regels van KTH-19. De oude tabel `app_feedback` werd bij migratie 1062 overgenomen met `ai_code = 'oud'` (`migraties/1062-feedback.sql:44-45`).
- **Gegevens:** schrijft `feedback`.
- **Toets:** `kantoor/toets-feedback.mjs:58-62`; `urenapp/toets.mjs:119`.
- **Zekerheid:** `[gecontroleerd]`. Omdat de `uuid` per verzoek nieuw is, maakt een tweede tik een tweede melding (zie [knelpunten](../../knelpunten.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Herkenning van het oude verzoek | `kantoor/feedback.mjs:197` |
| De knop in de Uren-app | `urenapp/urenapp.js:1613` |
