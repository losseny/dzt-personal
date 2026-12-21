# Module: Uitrol en bewaking

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent, in twee pogingen; de eerste schreef de functionaliteiten en de onderwerpbestanden, de tweede liep ze na tegen de code en schreef dit hoofdbestand), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Uitrol en bewaking is alles wat het portaal laat draaien en in de gaten houdt, buiten de server zelf: de server starten en herstarten als geplande taak van Windows, een nieuwe versie uitrollen en terugrollen, de back-up van de database met een versleutelde kopie naar Google Drive, de herstelproef, de wachter die de server en de tunnel herstelt en de eigenaar mailt en de eigen voordeur voor het klantportaal. Bijna alles is een script op de opdrachtregel of een taak zonder scherm. Het enige wat een gebruiker in het portaal ziet is de rij Back-up en de taken `backup` en `github` in Command, Instellingen, tab "AI en automatisering" (`app.js:3132`, `app.js:3308-3309`). Van buitenaf is er één route: `GET /api/health` (`server.mjs:1305`).

## Afbakening en bestanden

Erbij: het slot op productie; eenmalig inrichten (`setup.mjs`); stoppen en starten (`herstart.mjs`); het serverlog per dag; de laatste goede commit; de uitrol-controle, uitrollen, bijwerken, terugrollen en een migratie terugdraaien (`uitrol.mjs`); de back-up op vaste momenten en op verzoek, de eigen dumps van de privéschema's, de kopie naar Drive, het codepakket, de lichte factuurback-up, ontsleutelen en de bewaking van de GitHub-push (`backup.mjs`); de herstelproef; de wachter met al zijn onderdelen; de externe controle vanaf GitHub; de map `voordeur/` en de tweede luisteraar in `server.mjs`; uit `scripts/` de geplande taken, de proefserver, opruimen en de AI-meting.

Niet erbij (zie [koppelingen](koppelingen.md)): de server zelf, zijn hosts en zijn nette afsluiting (module server); `db.mjs` en de migraties (module datamodel); `geheimen.mjs`, `drive.mjs` en `sleutel-backup.mjs` (module geheimen-en-koppelingen); het register van achtergrondtaken (module achtergrond-en-ai); de toetsketen en de toetsdatabase (module toetsen-en-poorten); de 43 scripts in `scripts/` die sinds het besluit van Losseny van 21 december 2026 elk bij hun eigen module horen (welke module en welke functionaliteit: [UIT-38](functionaliteiten/scripts/uit-38-beheerscripts-van-andere-modules.md)).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `productieslot.mjs` | Het slot op productie: `slotReden`, `eisProductie` | 35 |
| `setup.mjs` | Eenmalig inrichten: rollen, database, migraties | 66 |
| `herstart.mjs` | De server stoppen op poort en starten; het serverlog; de laatste goede commit | 86 |
| `uitrol.mjs` | Uitrol-controle, herstart via de taak, terugrollen, terugmigratie | 178 |
| `backup.mjs` | Back-up, versleutelen, Drive-kopie, codepakket, factuurback-up, GitHub-bewaking, zelftoets | 375 |
| `herstelproef.mjs` | Een back-up terugzetten in een wegwerpcluster en controleren | 161 |
| `wachter.mjs` | De wachter: herstellen, meten, sluiten, mailen, AI-login, signalen, opdrachten | 476 |
| `scripts/taak-uren.ps1` | De geplande taken `DZT Uren` en `DZT Uren Wachter` registreren en weghalen | 68 |
| `scripts/proef.mjs` | De proefserver op een wegwerpdatabase | 973 |
| `scripts/opruimen.mjs` | Opruimen als proefrun (toont alleen) | 79 |
| `scripts/ai-meting.mjs` | AI-meting uit het serverlog | 42 |
| `voordeur/inrichten.sh` | Een Linux-server inrichten als voordeur | 51 |
| `voordeur/Caddyfile` | De configuratie van Caddy | 29 |
| `voordeur/wg-voordeur.conf.voorbeeld`, `voordeur/wg-dzt-uren.conf.voorbeeld` | Voorbeelden voor WireGuard | 10 en 11 |
| `voordeur/LEESMIJ.md` | De stappen en de stand van de voordeur | 65 |
| `.github/workflows/portaal-bereikbaar.yml` | De externe controle vanaf GitHub | 17 |
| `server.mjs` | `GET /api/health`, het deel `backup` van `GET /api/achtergrond`, het slot bij de start, de taken `backup` en `github`, de aansluiting van de factuurback-up, de luisteraar van de voordeur | 2411 (deel) |
| `app.js` | De rij Back-up in de tab "AI en automatisering" | 10624 (deel) |
| `package.json` | De opdrachten `setup`, `bijwerken`, `herstart`, `uitrollen`, `terugrollen`, `terugmigratie`, `backup`, `taak`, `taak-uit`, `herstelproef`, `herstelproef:drive` | (deel) |
| `uitrol-toets.mjs` | Toets van de uitrol-controle en het terugrollen | 90 |
| `productieslot-toets.mjs` | Toets van het slot | 47 |
| `wachter-toets.mjs` | Toets van de pure delen van de wachter (niet in de keten) | 100 |
| `toets.mjs` | Het deel over health en FUND-09 (back-up en herstel) | 3108 (deel) |

De module heeft geen eigen migraties en geen eigen tabellen (zie [gegevens](gegevens.md)).

Routes, taken en schermen van deze module in gedeelde bestanden: `GET /api/health` (`server.mjs:1303-1308`); het deel `backup` van `GET /api/achtergrond` (`server.mjs:686-691`); het slot bij de start van de server (`server.mjs:1694-1696`); de aansluiting `naUitgeven` van de factuurback-up (`server.mjs:1765`); de luisteraar van de voordeur (`server.mjs:1793-1805`) met `bezoekerIp` (`server.mjs:1261-1264`); de taken `backup` en `github` (`server.mjs:2399-2409`); de rij Back-up in `achtergrondTab` (`app.js:3193`, `app.js:3308-3309`). In `werk/scherm.js` en `dzt-schil.js` staat niets van deze module: zoeken op `api/health`, `api/achtergrond`, `backup`, `back-up` en `wachter` geeft daar geen treffer.

Routes uit de inventaris: de bronbestanden van de module bevatten geen routes. `GET /api/achtergrond` staat in `inventaris/routes/hoofdmap.md` (regel 686); `GET /api/health` staat niet in de inventaris, omdat de route in `server.mjs` anders is geschreven dan het patroon van de inventaris (`server.mjs:1305`). Beide staan bij een functionaliteit: UIT-22 en UIT-20.

Gelezen, helemaal: `productieslot.mjs`, `setup.mjs`, `herstart.mjs`, `uitrol.mjs`, `herstelproef.mjs`, `scripts/taak-uren.ps1`, `voordeur/Caddyfile`, `.github/workflows/portaal-bereikbaar.yml`; in de eerste poging ook `scripts/opruimen.mjs`, `scripts/ai-meting.mjs`, `scripts/kantoor.mjs`, `scripts/eigenaar-slot.mjs` en de overige bestanden in `voordeur/`.

Gelezen, deels: `backup.mjs` (1-300 in de tweede poging; de zelftoets 301-375 in de eerste); `wachter.mjs` (1-160 en 300-476 in de tweede poging; de mailtekst 161-299 in de eerste); `server.mjs` (686-696, 1261-1264, 1303-1308, 1694-1707, 1742-1743, 1765-1771, 1777-1779, 1793-1805, 2261-2262, 2399-2409 en de regels die zoeken op `backup`, `health`, `voordeur`, `herstart` en `productieslot` oplevert); `app.js` (3132, 3193-3201, 3308-3309); `db.mjs` (64-83 en in de eerste poging 17-26, 43, 56-61, 85-95); `package.json` (7-19, 26-28, 38-42); `scripts/proef.mjs` (1-175 en 288-357 in de eerste poging; 28-41 opnieuw in de tweede); `CLAUDE.md` (74, 78-88, 98-130, 171-186, 217, 3371-3405); `docs/handboek/uitrollen.md` (11, 116, 146, 195, 200); `voordeur/LEESMIJ.md` (20-26 opnieuw in de tweede poging); de toetsbestanden op de koppen van hun blokken.

Niet gelezen: `drive.mjs`, `geheimen.mjs`, `klantportaal/smtp.mjs`, `mail/gmail/crypto.mjs`, `toetsdb.mjs`, `kantoor/feedback-werk.mjs`, `codex/publicatie.mjs` (buiten de afbakening, alleen als koppeling genoemd); 41 van de 43 scripts van andere modules in `scripts/` (alleen de kopregel; ze horen sinds 21 december 2026 bij hun eigen module en zijn daar beschreven, zie UIT-38); `scripts/proef.mjs` 176-287 en vanaf 358 (alleen doorzocht); `docs/handboek/storingsdraaiboek.md` (alleen op trefwoorden); de plannen in `plannen/` waar de code naar verwijst (die staan niet in de repo). Zie ook [open vragen](open-vragen.md).

`offline-en-toestellen.md` ontbreekt: de module heeft geen scherm op een toestel, geen wachtrij en geen kopie op het toestel.

## Wie mag wat

De module kent geen rechten uit `rol_permissie`. Wie iets mag, hangt af van de plek waar het script draait, van het slot en van wat iemand op de server kan.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen die het adres kan bereiken | `GET /api/health` opvragen, zonder identiteit | `server.mjs:1303-1308` |
| De eigenaar (het account gelijk aan `EIGENAAR`) | De stand van de back-up en de taken `backup` en `github` zien in Instellingen | `server.mjs:687`, `app.js:3132` |
| Wie een terminal heeft in de productiemap `C:\dzt-uren`, zonder `DZT_AGENT=codex` | Herstarten, inrichten, uitrollen, terugrollen, een migratie terugdraaien, een back-up op verzoek | `productieslot.mjs:19-27`, `herstart.mjs:9`, `setup.mjs:17`, `uitrol.mjs:141`, `uitrol.mjs:143`, `uitrol.mjs:156`, `backup.mjs:285` |
| Wie buiten de productiemap werkt met `UREN_PG` gezet | Alleen wat het slot in de gewone vorm toelaat: de server starten, een back-up op verzoek, een migratie terugdraaien, elk op de database van `UREN_PG` | `productieslot.mjs:24`, `server.mjs:1696`, `backup.mjs:285`, `uitrol.mjs:156` |
| Een proces met `DZT_AGENT=codex` | Niets van wat achter het slot staat, ook niet in de productiemap | `productieslot.mjs:20-22` |
| Wie het wachtwoord van de PostgreSQL-superuser kent | `setup.mjs` draaien (en dus `npm run bijwerken`) | `setup.mjs:32-36` |
| Wie PowerShell als beheerder draait en het Windows-wachtwoord kent | De geplande taken registreren of weghalen | `scripts/taak-uren.ps1:12-13`, `scripts/taak-uren.ps1:41` |
| Wie een terminal heeft, zonder slot | De uitrol-controle, de herstelproef, ontsleutelen, de opdrachten van de wachter, `scripts/opruimen.mjs`, `scripts/ai-meting.mjs`, de proefserver | `uitrol.mjs:130-139`, `herstelproef.mjs:122`, `backup.mjs:293`, `wachter.mjs:452-476`, `scripts/proef.mjs:39-40` |
| De geplande taak `DZT Uren` | `node herstart.mjs` draaien bij opstarten, bij aanmelden en elke 5 minuten | `scripts/taak-uren.ps1:30-38` |
| De geplande taak `DZT Uren Wachter` | `node wachter.mjs` draaien elke 5 minuten; mag de taak `DZT Uren` en de taak `Ketting Tunnel` starten en stoppen, `herstart.mjs` los starten en programma's uit de lijst `SLUITEN` sluiten | `scripts/taak-uren.ps1:49-54`, `wachter.mjs:369-381`, `wachter.mjs:402` |
| De voordeur (het adres `config.voordeur.van`) | Verzoeken voor de host van het klantportaal doorgeven aan de tweede luisteraar; elk ander adres of elke andere host krijgt 404 | `server.mjs:1796-1800` |
| De ontvanger van de wachtermail | Een vast adres in de code (namen niet overgenomen) | `wachter.mjs:41`, `wachter.mjs:358` |

De 43 scripts in `scripts/` die sinds 21 december 2026 bij andere modules horen, staan niet meer in deze tabel (zie [UIT-38](functionaliteiten/scripts/uit-38-beheerscripts-van-andere-modules.md)). Wat over hun toegang tot de database is gezien, staat bij knelpunt 25 in [knelpunten](knelpunten.md).

## Functionaliteiten

38 functionaliteiten, in zes groepen. Elke groep is een submap van `functionaliteiten/`.

| Groep | Submap | Codes |
|---|---|---|
| Starten | `functionaliteiten/starten/` | UIT-01 tot en met UIT-06 |
| Uitrollen | `functionaliteiten/uitrollen/` | UIT-07 tot en met UIT-11 |
| Back-up | `functionaliteiten/back-up/` | UIT-12 tot en met UIT-21 |
| Wachter | `functionaliteiten/wachter/` | UIT-22 tot en met UIT-32 |
| Voordeur | `functionaliteiten/voordeur/` | UIT-33 en UIT-34 |
| Scripts | `functionaliteiten/scripts/` | UIT-35 tot en met UIT-38 |

De stand in productie van alles wat van een geplande taak, een bestand op de server of `config.json` afhangt is `[onbekend]`; de kolom zegt wat de code doet.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| UIT-01 | De server als geplande taak inrichten en weghalen | aan (script); registratie in productie `[onbekend]` | [uit-01](functionaliteiten/starten/uit-01-de-server-als-geplande-taak-inrichten-en-weghalen.md) |
| UIT-02 | De server stoppen en opnieuw starten | aan | [uit-02](functionaliteiten/starten/uit-02-de-server-stoppen-en-opnieuw-starten.md) |
| UIT-03 | Het serverlog per dag | aan, alleen bij een start via `herstart.mjs` | [uit-03](functionaliteiten/starten/uit-03-het-serverlog-per-dag.md) |
| UIT-04 | De laatste goede commit vastleggen | aan | [uit-04](functionaliteiten/starten/uit-04-de-laatste-goede-commit-vastleggen.md) |
| UIT-05 | Het slot op productie | aan | [uit-05](functionaliteiten/starten/uit-05-het-slot-op-productie.md) |
| UIT-06 | Eenmalig inrichten: rollen, database en migraties | aan | [uit-06](functionaliteiten/starten/uit-06-eenmalig-inrichten-rollen-database-en-migraties.md) |
| UIT-07 | Uitrol-controle: alle modules inlezen en koppelen | aan | [uit-07](functionaliteiten/uitrollen/uit-07-uitrol-controle-alle-modules-inlezen-en-koppelen.md) |
| UIT-08 | Uitrollen: controle, back-up en herstart via de taak | aan | [uit-08](functionaliteiten/uitrollen/uit-08-uitrollen-controle-back-up-en-herstart-via-de-taak.md) |
| UIT-09 | Bijwerken na migraties of rollen | aan | [uit-09](functionaliteiten/uitrollen/uit-09-bijwerken-na-migraties-of-rollen.md) |
| UIT-10 | Terugrollen naar de laatste goede commit | aan | [uit-10](functionaliteiten/uitrollen/uit-10-terugrollen-naar-de-laatste-goede-commit.md) |
| UIT-11 | Een migratie terugdraaien | aan | [uit-11](functionaliteiten/uitrollen/uit-11-een-migratie-terugdraaien.md) |
| UIT-12 | Back-up van de database op vaste momenten | aan; niet als `UREN_PG` gezet is | [uit-12](functionaliteiten/back-up/uit-12-back-up-van-de-database-op-vaste-momenten.md) |
| UIT-13 | Back-up op verzoek | aan | [uit-13](functionaliteiten/back-up/uit-13-back-up-op-verzoek.md) |
| UIT-14 | Eigen lokale dumps van de privéschema's | aan, deel van elke back-up | [uit-14](functionaliteiten/back-up/uit-14-eigen-lokale-dumps-van-de-priveschemas.md) |
| UIT-15 | Versleutelde kopie naar Google Drive | aan als de wachtwoordzin en de Drive-aanmelding er zijn; anders `niet ingericht` | [uit-15](functionaliteiten/back-up/uit-15-versleutelde-kopie-naar-google-drive.md) |
| UIT-16 | De code buiten de machine | aan, deel van de Drive-kopie | [uit-16](functionaliteiten/back-up/uit-16-de-code-buiten-de-machine.md) |
| UIT-17 | Lichte factuurback-up na Uitgeven | aan; niet als `UREN_PG` gezet is | [uit-17](functionaliteiten/back-up/uit-17-lichte-factuurback-up-na-uitgeven.md) |
| UIT-18 | Een versleuteld bestand ontsleutelen | aan | [uit-18](functionaliteiten/back-up/uit-18-een-versleuteld-bestand-ontsleutelen.md) |
| UIT-19 | Herstelproef in een wegwerpcluster | aan | [uit-19](functionaliteiten/back-up/uit-19-herstelproef-in-een-wegwerpcluster.md) |
| UIT-20 | De stand van de back-up in Instellingen › Achtergrond | aan | [uit-20](functionaliteiten/back-up/uit-20-de-stand-van-de-back-up-in-instellingen-achtergrond.md) |
| UIT-21 | Bewaking van de GitHub-push | aan; niet als `UREN_PG` gezet is | [uit-21](functionaliteiten/back-up/uit-21-bewaking-van-de-github-push.md) |
| UIT-22 | De gezondheidsroute | aan | [uit-22](functionaliteiten/wachter/uit-22-de-gezondheidsroute.md) |
| UIT-23 | De server herstellen als hij niet antwoordt | aan als de wachtertaak geregistreerd is | [uit-23](functionaliteiten/wachter/uit-23-de-server-herstellen-als-hij-niet-antwoordt.md) |
| UIT-24 | De tunnel herstarten als het portaal van buitenaf weg is | aan, als UIT-23 | [uit-24](functionaliteiten/wachter/uit-24-de-tunnel-herstarten-als-het-portaal-van-buitenaf-weg-is.md) |
| UIT-25 | Meten: antwoordtijd, geheugen en processor | aan | [uit-25](functionaliteiten/wachter/uit-25-meten-antwoordtijd-geheugen-en-processor.md) |
| UIT-26 | Programma's sluiten bij weinig geheugen | aan, tenzij `logs/wachter.sluiten-uit` bestaat | [uit-26](functionaliteiten/wachter/uit-26-programmas-sluiten-bij-weinig-geheugen.md) |
| UIT-27 | Mail bij een probleem, bij herstel en na de nacht | aan, tenzij `logs/wachter.mail-uit` bestaat | [uit-27](functionaliteiten/wachter/uit-27-mail-bij-een-probleem-bij-herstel-en-na-de-nacht.md) |
| UIT-28 | Mail bij een structureel probleem | aan, onder de schakelaar van de mail | [uit-28](functionaliteiten/wachter/uit-28-mail-bij-een-structureel-probleem.md) |
| UIT-29 | Bewaking van de AI-login | aan, onder de schakelaar van de mail | [uit-29](functionaliteiten/wachter/uit-29-bewaking-van-de-ai-login.md) |
| UIT-30 | Signalen: back-up te oud, schijf bijna vol, tunnel dubbel | aan, onder de schakelaar van de mail | [uit-30](functionaliteiten/wachter/uit-30-signalen-back-up-te-oud-schijf-bijna-vol-tunnel-dubbel.md) |
| UIT-31 | Schakelaars, stand, pauze, proefmail en droog | aan | [uit-31](functionaliteiten/wachter/uit-31-schakelaars-stand-pauze-proefmail-en-droog.md) |
| UIT-32 | Externe controle vanaf GitHub | het bestand staat in de repo; of de workflow draait `[onbekend]` | [uit-32](functionaliteiten/wachter/uit-32-externe-controle-vanaf-github.md) |
| UIT-33 | De eigen voordeur inrichten met Caddy en WireGuard | klaargezet; "nog niet ingericht" volgens `voordeur/LEESMIJ.md:24` `[alleen documentatie]` | [uit-33](functionaliteiten/voordeur/uit-33-de-eigen-voordeur-inrichten-met-caddy-en-wireguard.md) |
| UIT-34 | De tweede luisteraar voor de voordeur | uit zolang `config.voordeur` niet is ingevuld (`server.mjs:1796`) | [uit-34](functionaliteiten/voordeur/uit-34-de-tweede-luisteraar-voor-de-voordeur.md) |
| UIT-35 | De proefserver | aan | [uit-35](functionaliteiten/scripts/uit-35-de-proefserver.md) |
| UIT-36 | Opruimen als proefrun | aan (toont alleen) | [uit-36](functionaliteiten/scripts/uit-36-opruimen-als-proefrun.md) |
| UIT-37 | AI-meting uit het serverlog | aan | [uit-37](functionaliteiten/scripts/uit-37-ai-meting-uit-het-serverlog.md) |
| UIT-38 | Beheerscripts van andere modules | verplaatst naar functionaliteiten in 28 modules (tabel in UIT-38) | [uit-38](functionaliteiten/scripts/uit-38-beheerscripts-van-andere-modules.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen die de module leest, de bestanden op de server en de eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| De taken `backup` en `github` en wat buiten het register loopt | [achtergrondtaken.md](achtergrondtaken.md) |
| Schakelaars als bestand, omgevingsvariabelen, vaste waarden | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern, Claude (MCP) | [koppelingen.md](koppelingen.md) |
| Besluiten: wie, wanneer, bron | [herkomst.md](herkomst.md) |
| Toetsen en wat ze niet dekken | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De oude groepsbeschrijving in UIT-38 is weggehaald; UIT-38 is nu een verwijzing met per script de module en de functionaliteit (besluit Losseny, 21 december 2026: *"alles klopt"*). De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `scripts/codex.mjs` | `samenwerking` | 1 | 5 |
| `scripts/concept-meting.mjs` | `mail-weging-en-concepten` | 1 | 0 |
| `scripts/deel.mjs` | `gedeeld-uit-whatsapp` | 1 | 1 |
| `scripts/droogloop-offertewijziging.mjs` | `mail-naar-werk` | 1 | 2 |
| `scripts/eigenaar-slot.mjs` | `identiteit` | 1 | 1 |
| `scripts/fit.mjs` | `prive` | 1 | 2 |
| `scripts/groei.mjs` | `prive` | 1 | 4 |
| `scripts/harvest-afkoppelen.mjs` | `harvest-en-overstap` | 1 | 2 |
| `scripts/harvest-betaald.mjs` | `facturen` | 1 | 1 |
| `scripts/hr-plusmin.mjs` | `hr-en-offboarding` | 1 | 1 |
| `scripts/hr-vul.mjs` | `hr-en-offboarding` | 1 | 1 |
| `scripts/idee.mjs` | `verslag-en-opnames` | 1 | 1 |
| `scripts/inkoop.mjs` | `inkoop` | 1 | 1 |
| `scripts/intake-droogloop.mjs` | `service` | 1 | 0 |
| `scripts/kantoor-bericht.mjs` | `kantoor-motor` | 1 | 0 |
| `scripts/kantoor-leads.mjs` | `kantoor-motor` | 1 | 2 |
| `scripts/kantoor.mjs` | `kantoor-motor` | 1 | 1 |
| `scripts/ketens.mjs` | `regels-en-ketens` | 1 | 2 |
| `scripts/klantmail.mjs` | `klantportaal` | 1 | 1 |
| `scripts/learning.mjs` | `learning` | 1 | 5 |
| `scripts/licentie-import.mjs` | `project-uitvoering` | 1 | 1 |
| `scripts/locatie.mjs` | `werknemers-en-locatie` | 1 | 1 |
| `scripts/mail-tekstherstel.mjs` | `mail-kern` | 1 | 0 |
| `scripts/mail.mjs` | `mail-kern` | 1 | 2 |
| `scripts/marketing.mjs` | `marketing-en-content` | 1 | 1 |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | 1 | 0 |
| `scripts/neryx-box.mjs` | `project-documenten` | 1 | 1 |
| `scripts/offerte-versie-samenvoegen.mjs` | `offertes` | 1 | 0 |
| `scripts/oplevering.mjs` | `project-uitvoering` | 1 | 1 |
| `scripts/opvolgen.mjs` | `kansen` | 1 | 1 |
| `scripts/rinkel.mjs` | `rinkel` | 1 | 3 |
| `scripts/sales-import.mjs` | `kansen` | 1 | 1 |
| `scripts/salesapp.mjs` | `kansen` | 1 | 1 |
| `scripts/sleutel-mcp.mjs` | `geheimen-en-koppelingen` | 1 | 0 |
| `scripts/stemnotitie.mjs` | `verslag-en-opnames` | 1 | 1 |
| `scripts/strategie.mjs` | `prive` | 1 | 1 |
| `scripts/triage.mjs` | `service` | 1 | 0 |
| `scripts/uren.mjs` | `uren` | 1 | 1 |
| `scripts/verbouwing.mjs` | `prive` | 1 | 1 |
| `scripts/vraag.mjs` | `assistent-en-gesprek` | 1 | 0 |
| `scripts/webaanvraag.mjs` | `kansen` | 1 | 1 |
| `scripts/werk.mjs` | `service` | 1 | 2 |
| `scripts/werknemers.mjs` | `werknemers-en-locatie` | 1 | 1 |
