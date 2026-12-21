# ACH-15 De standen van de AI-route en de omgeving per route

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal roept het model aan via de CLI. Welke toegang de CLI gebruikt, hangt af van de stand van de AI-route: `max` (de login van de CLI op de server), `api` (een API-sleutel), `bedrock` (Amazon Bedrock in een EU-regio) of `uit` (geen model). Per stand maakt de module de omgevingsvariabelen voor de CLI.
- **Stand in v1:** aan; zonder instelling is de stand `max` (`ai-route.mjs:45`, `ai-route.mjs:115`, `ai-route.mjs:74`).
- **Wie:** geen gebruiker; de stand wordt gezet via ACH-21.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `STANDEN` (`ai-route.mjs:23`), `zetRoute(s, { sleutels, regio, m })` (`ai-route.mjs:69-76`), `routeStand()` (`ai-route.mjs:77`), `bedrockEnv` (`ai-route.mjs:48-52`), `apiEnv` (`ai-route.mjs:59`), `zonderRoute` (`ai-route.mjs:62-66`).
- **Regels:**
  - De stand en de routes staan in het geheugen van het proces; `process.env` wordt niet gewijzigd (`ai-route.mjs:45`, `ai-route.mjs:68-70`).
  - De route `max` bestaat altijd en heeft geen eigen variabelen (`ai-route.mjs:70`).
  - `bedrock` en `api` bestaan alleen met een sleutel. Wordt een stand gevraagd waarvan de route ontbreekt, dan wordt de stand `max`; `uit` blijft `uit` (`ai-route.mjs:71-74`).
  - Bedrock krijgt zeven variabelen: de schakelaar voor Bedrock, de regio (standaard `eu-central-1`), de sleutel, het voorvoegsel `eu` en per alias het model (`ai-route.mjs:25`, `ai-route.mjs:50-51`).
  - De API-route krijgt de sleutel als `ANTHROPIC_API_KEY` en een eigen configuratiemap `dzt-ai-api` in de tijdelijke map van het systeem als `CLAUDE_CONFIG_DIR` (`ai-route.mjs:58-59`).
  - `zonderRoute` haalt alle routevariabelen en `ANTHROPIC_AUTH_TOKEN` uit een omgeving, zodat een variabele van buiten de route niet bepaalt (`ai-route.mjs:31-33`, `ai-route.mjs:62-66`).
- **Gegevens:** geen tabel in deze functies; de instelling wordt gelezen in ACH-16.
- **Toets:** `ai-route.mjs:253-265`.
- **Zekerheid:** `[gecontroleerd]`. Wat de CLI met deze variabelen doet, ligt buiten de repo `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetRoute`, `routeStand` | `ai-route.mjs:69`, `ai-route.mjs:77` |
| `bedrockEnv`, `apiEnv`, `zonderRoute` | `ai-route.mjs:48`, `ai-route.mjs:59`, `ai-route.mjs:62` |
| `VARS`, `BEDROCK_VARS` | `ai-route.mjs:33`, `ai-route.mjs:31` |
