# BEV-10 Software en versie per apparaat lezen en zetten

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team legt bij een server, client of toegangsregel vast welke versie van Windows, .NET, XProtect en TeamViewer erop draait. Met een bekende versie wordt een treffer zeker of vervalt hij (BEV-04).
- **Stand in v1:** aan, zonder vlag.
- **Wie:** `werk.gebruiken`, geen agent (`beveiliging/bot.mjs:303`, `beveiliging/bot.mjs:309`).
- **Schermen:** het paneel Software bij een apparaat in de documentatie van een project in Service, alleen bij de soorten server, client en toegang en niet voor een partner (`werk/scherm.js:1440-1453`, `werk/scherm.js:3123`). Vier invoervelden; een wijziging wordt bij het verlaten van het veld opgeslagen (`werk/scherm.js:1446-1448`). Geeft de leesroute niets terug, dan blijft het paneel verborgen (`werk/scherm.js:1445`).
- **Routes, functie of taak:** `GET /api/projectdocsoftware/:id` (`beveiliging/bot.mjs:302-306`); `PUT /api/projectdocsoftware/:id` (`beveiliging/bot.mjs:308-321`). Het id is dat van de rij in `projectdoc`. Het pad staat in `WERK_PAD` (`server.mjs:250`).
- **Regels:**
  - Lezen geeft per product de versie, de bron, de datum van wijzigen en de naam van wie het wijzigde (`beveiliging/bot.mjs:304-305`).
  - Schrijven: `product` is `windows`, `dotnet`, `xprotect` of `teamviewer`, anders 400 (`beveiliging/bot.mjs:310`); de versie is hooguit 60 tekens (`beveiliging/bot.mjs:312`); het apparaat moet van de soort server, client of toegang zijn, anders 404 (`beveiliging/bot.mjs:313-314`).
  - Een lege versie haalt de rij weg (`beveiliging/bot.mjs:316`). Anders wordt de rij gezet met bron `hand` en de gebruiker als wijziger (`beveiliging/bot.mjs:317-318`).
  - Audit `projectdoc.software` met het product, de oude en de nieuwe versie (`beveiliging/bot.mjs:319`).
  - De tabel kent ook de bron `neryx`; de gelezen code schrijft die niet (`migraties/1435-securitybot.sql:52`, `beveiliging/bot.mjs:317`).
  - De routes kijken niet naar het project of de klant van het apparaat; alleen naar het recht (`beveiliging/bot.mjs:303`, `beveiliging/bot.mjs:309`).
- **Gegevens:** leest `projectdoc`, `gebruiker`; leest en schrijft `projectdoc_software`; schrijft `audit_event`.
- **Toets:** `beveiliging/toets.mjs:163-172`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/projectdocsoftware/:id`, `PUT /api/projectdocsoftware/:id` | `beveiliging/bot.mjs:302`, `beveiliging/bot.mjs:308` |
| `softwarePaneel` | `werk/scherm.js:1440` |
| De tabel `projectdoc_software` | `migraties/1435-securitybot.sql:48-56` |
| Lezer in een andere module (Licentie) | `licentie/licentie.mjs:337` |
