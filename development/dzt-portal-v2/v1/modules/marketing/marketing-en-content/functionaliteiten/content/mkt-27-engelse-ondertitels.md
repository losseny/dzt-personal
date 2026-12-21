# MKT-27 Engelse ondertitels

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de Nederlandse tekst per zin laten vertalen naar Engels door Claude en daarna elke zin zelf aanpassen, voor een render met Engelse ondertitels.
- **Stand in v1:** achter de flag `content` (true) (MKT-20); start alleen op een klik (`content/routes.mjs:99`). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** het blok Engelse ondertitels in de editor (`content/scherm.js:224-241`, `content/scherm.js:268`): knop Vertaal naar Engels, een veld per zin (hooguit 400 tekens), een schakelaar Voorbeeld NL of EN en Opnieuw vertalen. Zolang de vertaling loopt, ververst het scherm elke 4000 ms (`content/scherm.js:274`).
- **Routes, functie of taak:** `POST /api/content/:id/vertaal` (`content/routes.mjs:100-108`); de vertaling zelf in `contentRonde` (`content/routes.mjs:197-204`) met `vraagClaudeStroom` en een time-out van 4 minuten (`server.mjs:2312-2313`); aanpassen per zin via `PUT /api/content/:id` (MKT-26).
- **Regels:** vertalen kan bij status `review` of `klaar` met woorden (`content/routes.mjs:104`) en niet als er al een vertaling wacht (`content/routes.mjs:105`); de oude vertaling wordt gewist (`content/routes.mjs:106`). Een zin eindigt op een punt, vraag- of uitroepteken of na 30 woorden (`content/kern.mjs:168-175`). De opdracht aan het model staat in `vertaalPrompt` (`content/kern.mjs:177-182`; termen niet overgenomen). Het antwoord moet precies evenveel strings geven als zinnen, elk hooguit 400 tekens; anders `vertaal_status = 'fout'` en geen halve vertaling (`content/kern.mjs:184-188`, `content/routes.mjs:201-203`). Verandert het aantal zinnen daarna (een verbeterd woord met een punt), dan past de vertaling niet meer en is Engels renderen geweigerd (`content/routes.mjs:34-35`, `content/routes.mjs:90`, `content/scherm.js:240`). In de render staat een Engelse regel zolang de zin wordt uitgesproken, in stukken van hooguit 7 woorden, de tijd verdeeld naar het aantal tekens (`content/kern.mjs:202-220`).
- **Gegevens:** schrijft `content_item` (`vertaling`, `vertaal_status`; kolommen uit `migraties/1142-content-vertaling.sql:3-5`).
- **Toets:** `content/toets.mjs:42`, `content/toets.mjs:140`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/content/:id/vertaal'`, `vertalingPast` | `content/routes.mjs:100`, `content/routes.mjs:35` |
| `zinnen`, `vertaalPrompt`, `keurVertaling`, `regelsVertaald` | `content/kern.mjs:168`, `content/kern.mjs:177`, `content/kern.mjs:185`, `content/kern.mjs:206` |
| De aanroep van het model | `server.mjs:2313` |
