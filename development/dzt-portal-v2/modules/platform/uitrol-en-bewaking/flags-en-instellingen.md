# Uitrol en bewaking: flags en instellingen

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft geen vlaggen in `feature_flag`. Haar schakelaars zijn bestanden, omgevingsvariabelen en vaste waarden in de code.

## Schakelaars als bestand

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `logs/wachter.pauze` | Bestaat het bestand, dan doet de wachter niets | bestaat niet | `wachter.mjs:473` |
| `logs/wachter.mail-uit` | Bestaat het bestand, dan verstuurt de wachter geen mail | bestaat niet (mail aan) | `wachter.mjs:53`, `wachter.mjs:352`, `wachter.mjs:461-464` |
| `logs/wachter.sluiten-uit` | Bestaat het bestand, dan sluit de wachter geen programma's | bestaat niet (sluiten aan) | `wachter.mjs:53`, `wachter.mjs:395` |

De stand van deze bestanden in productie is `[onbekend]`.

## Omgevingsvariabelen

| Sleutel | Wat hij doet | Vindplaats |
|---|---|---|
| `UREN_PG` | Gezet: het slot laat de gewone vorm toe buiten de productiemap; de taken `backup` en `github` en de factuurback-up draaien niet | `productieslot.mjs:24`, `server.mjs:2262`, `server.mjs:1765` |
| `DZT_AGENT` | Met de waarde `codex`: het slot is overal dicht | `productieslot.mjs:20` |
| `UREN_BACKUP_MAP` | Een andere map voor de back-ups (toets en proef) | `backup.mjs:22`, `scripts/proef.mjs:41`, `toets.mjs:19` |
| `UREN_REGELS_MAP` | Een andere map voor de regels in het codepakket | `backup.mjs:209` |
| `CLAUDE_BIN` | Het pad van de Claude-CLI voor de controle van de AI-login | `wachter.mjs:332` |
| `PROEF_POORT`, `PROEF_PORTAAL`, `PROEF_<onderdeel>` | De proefserver (UIT-35) | `scripts/proef.mjs:37`, `scripts/proef.mjs:356`, `scripts/proef.mjs:72-288` |

## Configuratie

| Sleutel | Wat hij doet | Vindplaats |
|---|---|---|
| `config.voordeur.adres`, `config.voordeur.van` | Beide ingevuld: de tweede luisteraar voor de voordeur | `server.mjs:1796-1802` |

## Vaste waarden in de code

| Waarde | Betekenis | Vindplaats |
|---|---|---|
| `C:\dzt-uren` | De productiemap | `productieslot.mjs:13`, `scripts/taak-uren.ps1:10`, `scripts/opruimen.mjs:9` |
| 8096 | De poort van de server | `herstart.mjs:11`, `uitrol.mjs:17`, `wachter.mjs:306`, `voordeur/Caddyfile:16` |
| `DZT Uren`, `DZT Uren Wachter`, `Ketting Tunnel` | Namen van geplande taken | `herstart.mjs:15`, `uitrol.mjs:17`, `scripts/taak-uren.ps1:9`, `wachter.mjs:369`, `wachter.mjs:378` |
| `module-1-uren` | De tak van productie | `uitrol.mjs:144`, `backup.mjs:277`, `scripts/opruimen.mjs:9` |
| 14 dagen, 500 MB | Bewaartijd en maximum per dag van het serverlog | `herstart.mjs:48`, `herstart.mjs:52` |
| 20 regels | Lengte van `laatste-goed.txt` | `uitrol.mjs:76` |
| 50 rondes van 2 s; ronde 10 | Wachten op health bij uitrollen; het moment van de losse start | `uitrol.mjs:109-112` |
| 03:30, 07:30, 11:30, 15:30, 19:30, 23:30 | De momenten van de back-up | `backup.mjs:34` |
| 14 | Aantal dagmappen dat blijft | `backup.mjs:25` |
| 1 GB of twee keer de vorige | Nodige vrije ruimte voor een back-up | `backup.mjs:132` |
| 10 min, 5 min, 2 min | Tijdslimiet van de bedrijfsdump, van een eigen dump en van de factuurdump | `backup.mjs:138`, `backup.mjs:145`, `backup.mjs:253` |
| 3600e3 ms | Na een mislukte back-up een nieuwe poging | `backup.mjs:46` |
| 30 | Aantal factuurdumps dat blijft | `backup.mjs:245` |
| 24 uur | Grens van de taak `github` | `backup.mjs:280` |
| `C:\Program Files\PostgreSQL\17\bin` | Het pad van de PostgreSQL-programma's | `backup.mjs:23` |
| `GRENS` | `lokaalMs: 2000`, `buitenMs: 3000`, `krapMB: 600`, `sluitMB: 1000`, `mailsPerDag: 4`, `sluitElkeMin: 60`, `structDagen: 3`, `backupUur: 6`, `schijfGB: 5` | `wachter.mjs:42` |
| 8 en 20 | De stille uren: voor 08:00 en vanaf 20:00 | `wachter.mjs:48` |
| `copilotapp.exe`, `chrome.exe` | Wat de wachter sluit | `wachter.mjs:43` |
| 8000 ms, 15000 ms | Tijdslimiet van de meting lokaal en van buitenaf | `wachter.mjs:306`, `wachter.mjs:309` |
| 5 MB | Grens voor het roteren van `wachter.log` | `wachter.mjs:443` |
| `ketting-cc` en het pad van `cloudflared` | De tunnel die de wachter telt | `wachter.mjs:338`, `wachter.mjs:344` |
| `10.77.0.1`, `10.77.0.2`, 51820, 1MB | Adressen en poort van WireGuard; de grens van de body in Caddy | `voordeur/inrichten.sh:29-35`, `voordeur/Caddyfile:14-16` |
| 3 dagen | Wanneer iets in `scripts/opruimen.mjs` als stil telt | `scripts/opruimen.mjs:9` |
| Een e-mailadres van de eigenaar | Ontvanger van de wachtermail; context van de eigen dumps | `wachter.mjs:41`, `backup.mjs:24` (namen niet overgenomen) |

## Plekken in de geheimenstore (alleen de naam)

`postgres-eigenaar`, `postgres` (`setup.mjs:37`, `backup.mjs:123`), `backup-zin` (`backup.mjs:188`), `smtp-relay` (`wachter.mjs:356`), `mail-sleutel` (`herstelproef.mjs:72`). De Drive-aanmelding leest `drive.toegang` (`backup.mjs:190`).
