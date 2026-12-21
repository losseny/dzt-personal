# Uitrol en bewaking: koppelingen

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

- **server** (`server.mjs`): `herstart.mjs` start de server met `import('./server.mjs')` (`herstart.mjs:77`). De server roept bij de start het slot aan en migreert (`server.mjs:1694-1703`), start de taken `backup` en `github` (`server.mjs:2400-2409`), sluit de factuurback-up aan (`server.mjs:1765`), bevat `GET /api/health` (`server.mjs:1305`), het deel `backup` van `GET /api/achtergrond` (`server.mjs:688-691`) en de luisteraar van de voordeur (`server.mjs:1796-1805`). De nette afsluiting bij een stopsein staat in de server; het commentaar zegt dat die bij het stoppen van de taak en bij `herstart.mjs` op Windows niet loopt (`server.mjs:1777-1791`).
- **datamodel** (`db.mjs`, `migraties/`): `setup.mjs` gebruikt `openDb`, `migreer` en `neemOver` (`setup.mjs:13`); `uitrol.mjs` gebruikt `openDb`, `terugMigratie` en `migraties` (`uitrol.mjs:159`); de herstelproef gebruikt `migraties` (`herstelproef.mjs:20`). Terugrollen noemt de migraties die sinds het doel zijn toegevoegd (`uitrol.mjs:93`).
- **geheimen-en-koppelingen** (`geheimen.mjs`, `drive.mjs`): `leesGeheim` en `zetGeheim` (`setup.mjs:12`, `backup.mjs:17`, `wachter.mjs:354`, `herstelproef.mjs:146`); Drive via `toegang`, `zorgVoorMap`, `upload`, `ruimOp`, `ruimCodeOp` en `haalNieuwste` (`backup.mjs:18`, `backup.mjs:190-196`, `backup.mjs:225`, `herstelproef.mjs:127-133`). De zin voor de back-up wordt gezet met `sleutel-backup.mjs` (`package.json:38`), dat bij die module hoort.
- **achtergrond-en-ai** (`achtergrond.mjs`): het register `elke` draait de taken `backup` en `github` (`server.mjs:1742-1743`); `scripts/ai-meting.mjs` leest de regels die `meetRegel` schrijft (`scripts/ai-meting.mjs:2`). De wachter bewaakt de login van de Claude-CLI waar de AI van het portaal op draait (`wachter.mjs:328-336`).
- **toetsen-en-poorten** (`toets.mjs`, `toetsdb.mjs`, `toets-keten.mjs`): de proefserver gebruikt `toetsDatabase` (`scripts/proef.mjs:31-32`); `uitrol-toets.mjs`, `productieslot-toets.mjs` en `backup.mjs --toets` staan in de keten (`package.json:17-18`); `toets.mjs` roept `maakBackup` en `herstel` aan (`toets.mjs:29-30`, `toets.mjs:1511`).
- **facturen** (`facturen.mjs`): roept na Uitgeven `naUitgeven` aan, in productie `planFactuurBackup` (`facturen.mjs:548`, `server.mjs:1765`).
- **klantportaal** (`klantportaal/`): de wachter verstuurt mail met `stuurViaRelay` uit `klantportaal/smtp.mjs` (`wachter.mjs:355`); de voordeur is de ingang voor het klantportaal (`voordeur/LEESMIJ.md:1-8`); de mail van de wachter volgt volgens het commentaar de huisstijl van de klantmail (`wachter.mjs:169-170`).
- **mail-kern** (`mail/gmail/crypto.mjs`): de herstelproef opent tokens en wachtwoorden met `createVault` (`herstelproef.mjs:74`, `herstelproef.mjs:86`).
- **Privé** (Fit, Verbouwing, Groei): hun schema's krijgen een eigen lokale dump (`backup.mjs:141-160`); hun toetsen roepen `maakBackup` aan (`fit/toets.mjs:109`, `groei/toets.mjs:575`).
- **locatie**: `ZONDER_DATA` houdt `locatie_aanwezig` uit de back-up (`backup.mjs:28`); `locatie/toets.mjs:375-386` roept `maakBackup` en `herstel` aan.
- **command** (`app.js`): de tab "AI en automatisering" toont de rij Back-up (`app.js:3308-3309`).
- **samenwerking** (`codex/`, `AGENTS.md`): het slot sluit voor `DZT_AGENT=codex` (`productieslot.mjs:20-22`); `scripts/codex.mjs` is de publicatieroute voor Codex (`scripts/codex.mjs:1`).
- **hulp** (`hulp.mjs`): `vrijePoort` voor de herstelproef (`herstelproef.mjs:21`).
- **De scripts in `scripts/`** importeren uit de modules waar ze bij horen; de lijst staat bij [UIT-38](functionaliteiten/scripts/uit-38-beheerscripts-van-andere-modules.md). `scripts/uren.mjs` is beschreven in de module Uren.

## Extern

| Wat | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Windows Taakplanner (`schtasks`, `Stop-ScheduledTask`, `Register-ScheduledTask`) | starten, stoppen en registreren van taken | de stand van de taak | `herstart.mjs:23`, `uitrol.mjs:105-112`, `wachter.mjs:311`, `scripts/taak-uren.ps1:44-54` |
| Windows-processen (PowerShell, WMI, `tasklist`, `taskkill`) | stoppen op proces-id; een losse start via WMI | de lijst van processen | `herstart.mjs:18`, `uitrol.mjs:113`, `wachter.mjs:321-322`, `wachter.mjs:347`, `wachter.mjs:402` |
| PostgreSQL-programma's (`pg_dump`, `pg_restore`, `initdb`, `pg_ctl`, `createdb`, `dropdb`) | de verbinding en het wachtwoord in de omgeving | de dump; de inhoudsopgave | `backup.mjs:136`, `backup.mjs:162`, `herstelproef.mjs:44-49`, `herstelproef.mjs:116-117` |
| git | `status`, `rev-parse`, `log`, `diff`, `read-tree`, `commit`, `bundle`, `rev-list`, `reflog`, `worktree list`, `branch` | de stand van de repo | `herstart.mjs:73-74`, `uitrol.mjs:87-98`, `backup.mjs:217`, `backup.mjs:276-278`, `scripts/opruimen.mjs:26-28` |
| Google Drive | de versleutelde dump en het versleutelde codepakket | het id van het bestand; bij de herstelproef de nieuwste kopie | `backup.mjs:193`, `backup.mjs:224`, `herstelproef.mjs:133` |
| De mailrelay (SMTP) | het systeemrapport aan de eigenaar | de stand van de verzending | `wachter.mjs:358` |
| `cloudflared` | `tunnel info --output json ketting-cc` | het aantal verbindingen | `wachter.mjs:344` |
| De Claude-CLI | `auth status` | het veld `loggedIn` | `wachter.mjs:333` |
| Het eigen adres van buitenaf (`mijn.dztechnologies.dev`) | een `GET` zonder inhoud | de status en de antwoordtijd | `wachter.mjs:309`, `.github/workflows/portaal-bereikbaar.yml:17` |
| GitHub Actions | niets uit het portaal | een mail van GitHub bij een fout (volgens het commentaar) | `.github/workflows/portaal-bereikbaar.yml:1-3` |
| De server van de voordeur (Caddy, WireGuard, Let's Encrypt, de pakketbron van Caddy) | de configuratie uit `voordeur/` | verzoeken voor het klantportaal over WireGuard | `voordeur/inrichten.sh:40-46`, `voordeur/Caddyfile:7-27` |

## Claude (MCP)

De module heeft geen MCP-tools. In `inventaris/mcp-tools.md` staat geen tool die een bestand van deze module gebruikt `[gecontroleerd]` voor de bronbestanden: in geen ervan staat een definitie van een tool.
