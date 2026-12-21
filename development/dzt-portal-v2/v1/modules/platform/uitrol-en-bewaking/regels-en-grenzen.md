# Uitrol en bewaking: regels en harde grenzen

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Het slot op productie.** Starten, herstarten, inrichten, terugrollen en een back-up op verzoek weigeren buiten de productiemap (met de uitzondering `UREN_PG` voor de gewone vorm) en altijd met `DZT_AGENT=codex` (`productieslot.mjs:19-27`; de plekken staan bij [UIT-05](functionaliteiten/starten/uit-05-het-slot-op-productie.md)).
- **Eerst controleren, dan stoppen.** In `npm run uitrollen` komt de controle voor de back-up en de herstart; rood stopt de keten (`package.json:13`, `uitrol.mjs:136`).
- **Terugrollen wist geen geschiedenis.** Het is één nieuwe commit; alleen terug in de eigen geschiedenis, nooit naar een commit van een andere tak (`uitrol.mjs:91`, `uitrol.mjs:95-96`).
- **Terugrollen raakt de database niet**; een migratie terugdraaien kan alleen voor de laatste en alleen met een terugdraaiscript (`uitrol.mjs:150`, `uitrol.mjs:161`, `db.mjs:78`).
- **Niets doen bij ongecommit werk.** Terugrollen weigert (`uitrol.mjs:87`); de laatste goede commit wordt alleen vastgelegd bij een schone map (`herstart.mjs:74`).
- **Tonen voor doen.** Terugrollen en terugmigratie doen zonder `--ja` niets (`uitrol.mjs:151`, `uitrol.mjs:166`); `scripts/opruimen.mjs` verwijdert nooit (`scripts/opruimen.mjs:1`).
- **Een back-up telt pas na controle.** De dump staat eerst in `.bezig`; zonder tabeldata is het geen back-up; snoeien alleen na een geslaagde (`backup.mjs:162-168`).
- **Statusbestanden nooit half.** `laatste.json` en `wachter-stand.json` worden naast het bestand geschreven en dan hernoemd (`backup.mjs:177-180`, `wachter.mjs:445-446`).
- **Privé gaat niet naar Drive.** De drie privéschema's zitten niet in de bedrijfsdump; hun eigen dumps blijven lokaal (`backup.mjs:135-136`, `backup.mjs:139-140`, `backup.mjs:170`).
- **Aanwezigheid niet in de back-up.** `public.locatie_aanwezig` gaat zonder data mee (`backup.mjs:26-28`).
- **Wat de machine verlaat is versleuteld.** De Drive-kopie en het codepakket met AES-256-GCM; de sleutel komt uit een wachtwoordzin in de geheimenstore (`backup.mjs:72-76`, `backup.mjs:193`, `backup.mjs:224`).
- **Wachtwoorden nooit als argument of in een log.** Het databasewachtwoord gaat alleen via `PGPASSWORD` naar het kindproces (`backup.mjs:138`, `backup.mjs:173`); het Windows-wachtwoord en het wachtwoord van de superuser komen via verborgen invoer (`scripts/taak-uren.ps1:41`, `setup.mjs:19-26`).
- **In logs en mail geen inhoud.** Het serverlog krijgt bij een crash alleen de code en de plek (`herstart.mjs:65-66`); `wachter.log` alleen tijd, code en uitkomst (`wachter.mjs:27`, `wachter.mjs:38`); de mail alleen meetwaarden, tijden en procesnamen (`wachter.mjs:26`, `wachter.mjs:169-171`); `uitrol.log` alleen commits (`uitrol.mjs:9`, `uitrol.mjs:152`).
- **Grenzen aan de mail van de wachter.** Hooguit 4 per dag, niet tussen 20:00 en 08:00, één per probleem tenzij het erger wordt (`wachter.mjs:42`, `wachter.mjs:48`, `wachter.mjs:97-103`).
- **De wachter sluit nooit het portaal zelf.** Geen proces onder `node`, geen headless browser, geen kindproces; alleen per proces-id (`wachter.mjs:83-88`, `wachter.mjs:401-402`).
- **De wachter verandert niets aan de back-up of de tunnelconfiguratie bij een signaal** (`wachter.mjs:24`, `wachter.mjs:219`).
- **De herstelproef raakt de echte database niet.** Terugzetten gaat in een tijdelijk cluster of een eigen database die daarna weggaat (`herstelproef.mjs:2-3`, `herstelproef.mjs:43-47`, `herstelproef.mjs:116-118`).
- **De voordeur laat alleen de voordeur door.** De tweede luisteraar weigert elk ander bronadres en elke andere host met 404 (`server.mjs:1798`); Caddy geeft geen koppen van Cloudflare door (`voordeur/Caddyfile:17-21`).
- **De gezondheidsroute geeft niets prijs** (`server.mjs:1303`, `server.mjs:1307`).
- **De proefserver raakt productie niet.** Eigen database, eigen back-upmap, alleen `127.0.0.1` (`scripts/proef.mjs:30-41`, `scripts/proef.mjs:357`).
- **Audit.** De module schrijft geen rijen in `audit_event`: in de bronbestanden van de module komt geen aanroep van `audit` voor. Wat er gebeurde staat in de logbestanden van [gegevens](gegevens.md).
- **Idempotentie.** `setup.mjs` mag opnieuw draaien (`setup.mjs:6`, `setup.mjs:39`, `setup.mjs:52`); `legGoedVast` schrijft dezelfde commit niet twee keer achter elkaar (`uitrol.mjs:73`); één back-up tegelijk per proces (`backup.mjs:70`).
