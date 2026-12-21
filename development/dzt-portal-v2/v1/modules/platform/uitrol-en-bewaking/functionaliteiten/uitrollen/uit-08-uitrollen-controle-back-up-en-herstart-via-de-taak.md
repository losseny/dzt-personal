# UIT-08 Uitrollen: controle, back-up en herstart via de taak

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `npm run uitrollen` draait drie stappen achter elkaar: de uitrol-controle (UIT-07), een back-up op verzoek (UIT-13) en `uitrol.mjs herstart`, dat de taak `DZT Uren` stopt en start en wacht op `/api/health`.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft in de productiemap; de herstart staat achter het slot in de strenge vorm (`uitrol.mjs:141`).
- **Schermen:** geen scherm; `npm run uitrollen` (`package.json:13`).
- **Routes, functie of taak:** geen route; `herstart` (`uitrol.mjs:102-125`).
- **Regels:**
  - De stappen zijn met `&&` geketend: een rode controle of een mislukte back-up stopt voor de herstart (`package.json:13`; de exitcode van de back-up: `backup.mjs:289`).
  - De herstart onthoudt het proces dat op poort 8096 luistert, stopt de taak, wacht 3 seconden, stopt het oude proces als het nog leeft en start de taak met `schtasks /run` (`uitrol.mjs:104-107`).
  - Daarna 50 rondes van 2 seconden. In ronde 10: draait de taak dan niet, dan start het script `node herstart.mjs` los via WMI in de productiemap (`uitrol.mjs:109-115`).
  - Antwoordt `/api/health` met 200 en is het luisterende proces een ander dan het oude: "ok pid ..." en exitcode 0. Is het hetzelfde proces: exitcode 2 (`uitrol.mjs:116-119`).
  - Geen antwoord na alle rondes: "geen health na 100 s" en exitcode 1 (`uitrol.mjs:121`).
  - De taaknaam en de poort staan vast (`uitrol.mjs:17`).
  - De vaste uitrolmomenten uit de documentatie worden door dit script niet gecontroleerd; er staat geen tijdcontrole in `uitrol.mjs` (zie [verschillen](../../verschillen-documentatie-en-code.md)).
- **Gegevens:** geen tabellen.
- **Toets:** de herstart zelf: geen toets gevonden (`uitrol-toets.mjs:2` zegt "Geen herstart").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herstart` (PowerShell-blok) | `uitrol.mjs:102-125` |
| De opdracht `herstart` in `main` | `uitrol.mjs:141` |
| De keten van `npm run uitrollen` | `package.json:13` |
