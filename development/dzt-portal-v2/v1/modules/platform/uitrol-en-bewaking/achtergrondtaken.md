# Uitrol en bewaking: achtergrondtaken

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit de lijst `SOORT` in `achtergrond.mjs:46`.

## Taken in het register van de server

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `backup` | regel | `60_000` | Kijkt elke minuut of er na het laatste vaste moment al een back-up is; zo niet, dan `maakBackup` (UIT-12 tot en met UIT-16). Geeft `wacht`, `ok` of `mislukt` terug | `server.mjs:2400-2406` |
| `github` | regel | `3600e3` | Kijkt of `module-1-uren` meer dan een dag voorloopt op `origin` (UIT-21) | `server.mjs:2409` |

Beide staan in het blok dat niet draait als `UREN_PG` gezet is (`server.mjs:2261-2262`) en lopen via `elke` uit het register (`server.mjs:1742-1743`).

## Wat buiten het register loopt

| Wat | Ritme | Wat het doet | Vindplaats |
|---|---|---|---|
| De wekker van de factuurback-up | `setTimeout` van `60_000` na een uitgifte | UIT-17 | `backup.mjs:239-244` |
| De Windows-taak `DZT Uren` | bij opstarten, bij aanmelden, herhaling van 5 minuten | Start `node herstart.mjs`; een lopende instantie wordt genegeerd | `scripts/taak-uren.ps1:30-38` |
| De Windows-taak `DZT Uren Wachter` | elke 5 minuten | Start `node wachter.mjs`: één ronde (UIT-23 tot en met UIT-30) | `scripts/taak-uren.ps1:49-54` |
| Binnen een ronde van de wachter | minstens 30 minuten tussen twee controles | De AI-login en de signalen | `wachter.mjs:416`, `wachter.mjs:425` |
| Binnen een ronde van de wachter | één keer per dag | Structureel bekijken, metingen opruimen, het log roteren | `wachter.mjs:435-443` |
| De workflow `portaal-bereikbaar` | `cron: '7 7,10,13,16 * * *'` (UTC) | UIT-32 | `.github/workflows/portaal-bereikbaar.yml:9` |
| De luisteraar van de voordeur | nieuwe poging na `60_000` bij een fout | UIT-34 | `server.mjs:1803` |
| Het vastleggen van de laatste goede commit | hooguit 60 pogingen met 2000 ms ertussen na de start | UIT-04 | `herstart.mjs:81-84` |

Genoemd in de code maar niet in de repo: de Windows-taak `Ketting Tunnel` (`wachter.mjs:378-380`) en de Windows-taak "GitHub Push" (`backup.mjs:265`).
