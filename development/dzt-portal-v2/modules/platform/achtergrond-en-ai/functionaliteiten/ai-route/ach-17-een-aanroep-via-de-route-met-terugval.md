# ACH-17 Een aanroep van het model via de route, met terugval

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke startfunctie van het model geeft haar aanroep aan `metRoute`. Die start de aanroep met de omgeving van de route. Mislukt de route op inloggen, op een limiet of doordat de CLI ontbreekt, dan volgt de volgende route in de keten `bedrock`, `api`, `max`.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; de startfuncties van andere modules.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `metRoute(roep, { zonder, basis, log })` (`ai-route.mjs:93-108`), `foutSoort(m)` (`ai-route.mjs:41-43`). Aanroepen: `mail/weging.mjs:91`, `kantoor/motor.mjs:86`, `kantoor/motor.mjs:160`, `learning/kennis-aanpassen.mjs:107`, `dag/lijst.mjs:115`.
- **Regels:**
  - De keten begint bij de stand van het proces en bevat alleen routes die bestaan en niet in `zonder` staan (`ai-route.mjs:24`, `ai-route.mjs:95`).
  - De aanroep krijgt de omgeving zonder routevariabelen plus de variabelen van de route en de naam van de route (`ai-route.mjs:98`).
  - Terugval alleen als de foutcode eindigt op `login`, `limiet` of `cli_ontbreekt` en er nog een route volgt; anders komt de fout terug bij de aanroeper (`ai-route.mjs:34`, `ai-route.mjs:102-103`).
  - Bij de stand `max` bestaat de keten alleen uit `max`: er is dan geen terugval (`ai-route.mjs:24`, `ai-route.mjs:95`).
  - Een terugval komt één keer per wisseling in het log met de twee routes en de code, afgekapt op 40 tekens; lukt de eerste route weer, dan komt "terugval voorbij" in het log (`ai-route.mjs:99`, `ai-route.mjs:104-105`).
  - Het onderzoek met WebSearch geeft `zonder: ['bedrock']` mee (`kantoor/motor.mjs:197`).
  - `foutSoort` leest de foutregel van de CLI: `login` bij woorden over inloggen, een sleutel of 401; `limiet` bij woorden over een limiet, een tegoed of 429; anders niets (`ai-route.mjs:41-43`). De startfuncties maken daar hun eigen code van (bijvoorbeeld `learning/kennis-aanpassen.mjs:123`).
- **Gegevens:** geen.
- **Toets:** `ai-route.mjs:267-287`, `ai-route.mjs:330-335`.
- **Zekerheid:** `[gecontroleerd]` voor `metRoute` en `foutSoort`. De startfuncties zijn alleen op de regels met `metRoute`, `modelVoor` en `foutSoort` gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `metRoute`, `KETEN`, `TERUGVAL` | `ai-route.mjs:93`, `ai-route.mjs:24`, `ai-route.mjs:34` |
| `foutSoort`, `LOGIN`, `LIMIET` | `ai-route.mjs:43`, `ai-route.mjs:41`, `ai-route.mjs:42` |
| De startfuncties | `mail/weging.mjs:86`, `kantoor/motor.mjs:81`, `kantoor/motor.mjs:150`, `learning/kennis-aanpassen.mjs:99`, `dag/lijst.mjs:111` |
