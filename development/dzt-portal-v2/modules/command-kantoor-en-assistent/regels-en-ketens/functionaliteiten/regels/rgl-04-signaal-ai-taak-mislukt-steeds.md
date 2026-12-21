# RGL-04 Signaal: een AI-taak mislukt steeds

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een AI-taak die een aantal rondes op rij mislukt (fout of `budget_op`) en dat al een aantal minuten, wordt een urgent signaal op Open. Er zijn twee ingestelde regels: een voor gewone taken en een voor taken met één poging per dag of week.
- **Stand in v1:** aan; regels `model-faalt` (3 rondes, 30 minuten, vijf taken uitgezonderd) en `model-faalt-periode` (1 ronde, 0 minuten, alleen die vijf taken), beide voorstel en melding (`regels/werkstromen.json:9-22`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `#instellingen/achtergrond` (`regels/kern.mjs:50`).
- **Routes, functie of taak:** trigger `model_faalt` (`regels/kern.mjs:44-52`).
- **Regels:**
  - Velden: `rondes` geheel 1 tot 50, `minuten` geheel 0 tot 1440, `taak` en `behalve_taak` lijsten; `rondes` en `minuten` zijn verplicht (`regels/kern.mjs:45-46`).
  - Alleen actieve taken van soort `ai`, binnen `taak` en buiten `behalve_taak` (`regels/kern.mjs:48`).
  - Treffer als `reeks >= rondes` en de reeks al `minuten` loopt (`regels/kern.mjs:49`).
  - Sleutel `model:<naam>`; de zin noemt het aantal rondes, sinds wanneer, `budget_op` of de foutcode en het laatste succes (`regels/kern.mjs:50-51`).
  - Wat een reeks breekt of niet (de modelpauze, een ronde zonder aanroep) staat in het commentaar (`regels/kern.mjs:41-43`) en wordt in het achtergrondregister bepaald `[alleen documentatie]` voor deze module.
- **Gegevens:** geen tabel; het achtergrondregister.
- **Toets:** `regels/toets.mjs:74`, `regels/toets.mjs:100`, `regels/toets.mjs:272`, `regels/toets.mjs:280`, `regels/toets.mjs:306`.
- **Zekerheid:** `[gecontroleerd]` voor de trigger; `reeks` en `reeks_sinds` komen uit `achtergrond.mjs`, niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.model_faalt` | `regels/kern.mjs:44` |
