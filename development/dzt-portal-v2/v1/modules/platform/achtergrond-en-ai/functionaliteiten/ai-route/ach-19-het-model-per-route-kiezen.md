# ACH-19 Het model per route kiezen

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de startfuncties vragen een model met een alias (`haiku`, `sonnet`, `opus`) of een vaste id. Op Bedrock maakt de module van een vaste id de alias, zodat het model uit de EU-lijst wordt gebruikt.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `modelVoor(m, r)` (`ai-route.mjs:83-86`), de lijsten `MODELLEN` (`ai-route.mjs:28`) en `API_MODELLEN` (`ai-route.mjs:30`). Aanroepen: `mail/weging.mjs:94`, `kantoor/motor.mjs:89`, `learning/kennis-aanpassen.mjs:110`, `dag/lijst.mjs:118`.
- **Regels:**
  - Op elke route behalve `bedrock` blijft het model zoals gevraagd (`ai-route.mjs:84`).
  - Op `bedrock` wordt een id die begint met `claude-haiku-`, `claude-sonnet-` of `claude-opus-` de alias; een alias of een andere id blijft staan (`ai-route.mjs:85`).
  - `MODELLEN` geeft per alias de id voor Bedrock; een instelling kan per alias een andere id zetten (`ai-route.mjs:28`, `ai-route.mjs:71`, `ai-route.mjs:122`).
  - `API_MODELLEN` wordt alleen in de proef van de API-route gebruikt (`ai-route.mjs:30`, `ai-route.mjs:226`).
- **Gegevens:** het veld `modellen` in de instelling `ai.route` (gelezen in ACH-16).
- **Toets:** `ai-route.mjs:255-260`.
- **Zekerheid:** `[gecontroleerd]`. Het commentaar zegt dat de id's voor Bedrock niet zijn bevestigd in de documentatie van de leverancier (`ai-route.mjs:26-27`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `modelVoor` | `ai-route.mjs:83` |
| `MODELLEN`, `API_MODELLEN` | `ai-route.mjs:28`, `ai-route.mjs:30` |
