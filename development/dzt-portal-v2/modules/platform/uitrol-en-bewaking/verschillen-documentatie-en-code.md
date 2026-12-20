# Uitrol en bewaking: verschillen tussen documentatie en code

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:3376`, het commentaar `wachter.mjs:7` en `docs/handboek/storingsdraaiboek.md:70`: de wachter herstart de tunnel als het adres van het portaal van buitenaf weg is | De wachter meet het adres van het klantportaal, niet dat van het portaal (`wachter.mjs:308-309`) |
| `CLAUDE.md:3385`: bij weinig geheugen gaan ChatGPT, Copilot en Chrome dicht | De lijst is `copilotapp.exe` en `chrome.exe`; ChatGPT is eruit (`wachter.mjs:43`). Het commentaar `wachter.mjs:14` klopt wel |
| `CLAUDE.md:74`: `bijwerken` is setup, back-up, herstart | Er zit ook de uitrol-controle tussen: setup, controle, back-up, herstart (`package.json:8`) |
| `CLAUDE.md:217`: `uitrollen` is back-up, dan herstart | Eerst de controle: controle, back-up, herstart (`package.json:13`). `CLAUDE.md:106-107` beschrijft het wel zo |
| `CLAUDE.md:82`: "Twee uitrolmomenten per dag" | Dezelfde alinea noemt drie tijden (`CLAUDE.md:83`); `docs/handboek/uitrollen.md:11` ook drie. In `uitrol.mjs` en `herstart.mjs` staat geen controle op de tijd |
| De melding van het slot: "Productie herstart alleen vanuit C:\dzt-uren, op de vaste momenten" (`productieslot.mjs:26`) | Het slot kijkt alleen naar de map, `UREN_PG` en `DZT_AGENT` (`productieslot.mjs:19-27`) |
| `productieslot.mjs:3-4` en `CLAUDE.md:128-129`: het slot zit in `herstart.mjs`, `setup.mjs`, `backup.mjs --nu` en de start van `server.mjs` | Ook in drie opdrachten van `uitrol.mjs` (`uitrol.mjs:141`, `uitrol.mjs:143`, `uitrol.mjs:156`) |
| Het commentaar `backup.mjs:2`: "ingekort tot alleen de database" | De back-up maakt ook drie eigen dumps van privéschema's (`backup.mjs:141-160`) en stuurt één keer per dag een pakket met de code naar Drive (`backup.mjs:212-230`) |
| Het commentaar `backup.mjs:6`: de back-up staat op dezelfde schijf; een kopie buiten de machine komt later | Er gaat bij elke back-up een kopie naar Drive (`backup.mjs:170`, `backup.mjs:185-202`) |
| Het commentaar `backup.mjs:283` en `backup.mjs:309`: "de nachtelijke" | De back-up loopt op zes momenten per dag (`backup.mjs:34`) |
| `docs/handboek/uitrollen.md:116`: antwoordt health niet binnen 60 seconden, ga dan de ladder af | `uitrol.mjs herstart` wacht zelf 100 seconden en start na 20 seconden al los via WMI als de taak niet draait (`uitrol.mjs:109-121`) |
| `scripts/taak-uren.ps1:52`: de beschrijving van de wachtertaak zegt "herstelt ze" | De wachter meet, sluit programma's, mailt en bewaakt ook de AI-login en drie signalen (`wachter.mjs:384-433`) |
| `voordeur/LEESMIJ.md:24`: fase 2 "klaargezet, nog niet ingericht" (18 november 2026) | De code voor de tweede luisteraar staat in `server.mjs:1796-1805`; of `config.voordeur` is ingevuld is niet uit de repo te zien `[onbekend]` |
| `.github/workflows/portaal-bereikbaar.yml:3`: bij een fout mailt GitHub het account dat de workflow pushte | Niet in de code vast te stellen; het is een instelling bij GitHub `[alleen documentatie]` |
| `backup.mjs:265` en `CLAUDE.md:184`: een Windows-taak "GitHub Push" pusht elk uur | De taak en zijn script staan niet in de repo; de code bewaakt alleen of er gepusht is (`backup.mjs:275-281`) `[alleen documentatie]` |
| `CLAUDE.md:3375`: de wachter draait elke 5 minuten | Het ritme staat in `scripts/taak-uren.ps1:49`; `wachter.mjs` doet per start één ronde (`wachter.mjs:473-474`). Geen verschil, wel twee plekken |

Niet als verschil gevonden in de gelezen secties: de vaste momenten van de back-up, de 14 dagen lokaal, de factuurback-up, de grenzen van de wachter (`GRENS`), de mailregels (4 per dag, stille uren), de signalen, de externe controle en terugrollen komen op de gelezen punten overeen met de code (`CLAUDE.md:98-110`, `CLAUDE.md:171-186`, `CLAUDE.md:3371-3405`).
