# UIT-02 De server stoppen en opnieuw starten

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `herstart.mjs` stopt het node-proces dat op poort 8096 luistert en start daarna de server in hetzelfde proces (`import('./server.mjs')`). Dit is wat de taak `DZT Uren` draait.
- **Stand in v1:** aan.
- **Wie:** de taak `DZT Uren`, de wachter (UIT-23) en wie een terminal heeft in `C:\dzt-uren`; het slot op productie weigert elke andere map (UIT-05).
- **Schermen:** geen scherm; `npm run herstart` (`package.json:12`).
- **Routes, functie of taak:** geen route; het script `herstart.mjs`.
- **Regels:**
  - Eerst het slot, in de strenge vorm, voor er iets gestopt wordt (`herstart.mjs:9`).
  - Stoppen gaat op poort en niet op opdrachtregel; alleen een proces met de naam `node` dat niet het eigen proces is wordt gestopt (`herstart.mjs:1-2`, `herstart.mjs:18`).
  - Lukt het stoppen niet (exitcode 3: het proces is van de taak in een andere aanmeldsessie) en is er een terminal, dan stopt en start het script de taak `DZT Uren` en wacht het tot `/api/health` antwoordt: 60 pogingen met 500 ms ertussen (`herstart.mjs:14`, `herstart.mjs:21-30`). Zonder terminal of bij een andere fout: "Niets gestart" en exitcode 1 (`herstart.mjs:21`).
  - Daarna wacht het tot de poort vrij is: hooguit 50 keer 200 ms; blijft hij bezet, dan start er niets (`herstart.mjs:34-40`).
  - Voor de start: het serverlog (UIT-03) en het lezen van de draaiende commit (UIT-04).
  - De server zelf start via `await import('./server.mjs')`; `server.mjs` herkent de start via `herstart.mjs` aan `process.argv[1]` (`herstart.mjs:77`, `server.mjs:1694`).
  - Poort 8096 staat vast, met in het commentaar de poorten van andere systemen op dezelfde machine (`herstart.mjs:3`, `herstart.mjs:11`).
- **Gegevens:** geen tabellen.
- **Toets:** `productieslot-toets.mjs:32` (het slot staat voor het stoppen); `productieslot-toets.mjs:37-46` (weigert met `DZT_AGENT=codex`). Het stoppen en starten zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Stoppen op poort, de terugval via de taak | `herstart.mjs:16-31` |
| Wachten tot de poort vrij is (`bezet`) | `herstart.mjs:34-40` |
| De start van de server | `herstart.mjs:77`, `server.mjs:1694-1707` |
