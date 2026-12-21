# Module: Werknemers en locatie

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module heeft twee onderdelen die alleen voor de eigenaar zijn. **AI-werknemers** (`werknemers/`): een hook van Claude Code op een werkplek meldt per gebeurtenis de stand van een sessie aan het portaal; het scherm Werknemers op het portaal (`/#werknemers`, menu Werknemers onder Team) toont elke sessie als een collega met een kaart, de taaklijst, de volgende stap en de achtergrondtaken van vandaag; een belletje in de inbox meldt als een sessie wacht. **Locatie** (`locatie/`, fase 0): een toestel meldt verbinden en verbreken met het netwerk thuis of op kantoor; daaruit volgt één stand (thuis, kantoor of weg), een chip in de kop van Vandaag in Command, de rust na werktijd die werkpushes dempt en Vandaag in de avondstand zet. Daarnaast komt er een push bij aankomst op kantoor met de to-do's voor kantoor.

## Afbakening en bestanden

Erbij: de hook, het sein, de stand per sessie, het bord en zijn scherm, het belletje, het opruimen van sessies; het seintje, de stand thuis, kantoor of weg, de rust, de chip en de avondstand, de herinnering bij aankomst op kantoor, het opruimen van de stand en de functies die andere modules gebruiken (`inRust`, `huidigeStand`, `huidig`). De scripts `scripts/werknemers.mjs` en `scripts/locatie.mjs` zijn hier beschreven omdat ze de enige weg zijn om sleutels en schakelaars van deze module te zetten; volgens de indeling horen ze bij uitrol-en-bewaking.

Niet erbij (zie [koppelingen](koppelingen.md)): het pushsysteem en `werkStil` zelf (achtergrond-en-ai), Vandaag en Wat nu als geheel (command, vandaag-en-dag), `POST /api/naarhuis` (vandaag-en-dag), het kantoorscherm, het teambord en Wie is waar met `aanwezig_zelf` (profiel-en-team), de to-do's en het veld Bij aankomst (mail-naar-werk), de inbox (zoeken-en-inbox), de schil van het portaal (home, schil).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `werknemers/kern.mjs` | Keuring van het sein, de stand per sessie, signalen, volgende stap, `sleutelHash` | 120 |
| `werknemers/routes.mjs` | `maakSein`, `GET /api/werknemers`, de achtergrondcollega's, het belletje, het opruimen | 124 |
| `werknemers/hook.mjs` | De hook van Claude Code op de werkplek | 99 |
| `werknemers/toets.mjs` | Moduletoets | 179 |
| `locatie/kern.mjs` | Keuring van het seintje, de stand, de rust, de chip, `sleutelHash` | 58 |
| `locatie/routes.mjs` | `GET /api/aanwezig`, `maakSeintje`, `inRust`, `huidigeStand`, `ruimStandOp` | 84 |
| `locatie/herinnering.mjs` | De herinnering bij aankomst op kantoor | 63 |
| `locatie/scherm.js` | De chip en de avondstand op Vandaag | 41 |
| `locatie/toets.mjs` | Moduletoets | 396 |
| `scripts/werknemers.mjs` | Sleutels en vlaggen van de werknemers | 38 |
| `scripts/locatie.mjs` | Sleutels en beleid van de locatie | 49 |
| `migraties/701-locatie-aanwezig.sql` | `locatie_beleid`, `locatie_toestel`, `locatie_aanwezig` | 24 |
| `migraties/1293-werknemers.sql` | `werknemer_werkplek`, `ai_sessie`, `ai_gebeurtenis`, twee vlaggen, inbox-soort | 59 |
| `migraties/1295-werknemers-link.sql` | `ai_sessie.link` | 3 |
| `migraties/1475-kantoor-herinnering.sql` | `kantoor.herinnering`, `locatie_aanwezig.herinnerd` | 7 |
| `server.mjs` | Routes in de router, de twee ingangen vóór de identiteit, `/locatie-scherm.js`, drie taken | (deel) |
| `portaal/portaal.js` | Het scherm Werknemers en zijn route en kaart in Instellingen | (deel) |
| `dzt-schil.js` | Menu Werknemers en icoon | (deel) |
| `app.js`, `index.html`, `sw.js` | De plek van de chip, Wat nu in de avondstand, de stijl, `VOORAF` | (deel) |
| `push.mjs` | `werkStil` en `pushRonde` met `inRust` | (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:116-118` (imports), `server.mjs:306` (`GET /api/werknemers` op het portaal), `server.mjs:1071-1073` (routes), `server.mjs:1082-1085` (seintje en sein), `server.mjs:1197` (`/locatie-scherm.js`), `server.mjs:1424-1444` (`POST /api/seintje`, `POST /api/werknemers/sein`), `server.mjs:2208`, `server.mjs:2222-2224` (taken); `portaal/portaal.js:1759-1852`, `portaal/portaal.js:1938`, `portaal/portaal.js:2801`; `dzt-schil.js:686-687`, `dzt-schil.js:857`; `app.js:7348`, `app.js:7870`, `app.js:8372-8390`; `index.html:425-432`, `index.html:1884`; `sw.js:12`.

Gelezen, helemaal: alle niet-toetsbestanden in `werknemers/` en `locatie/`, `scripts/werknemers.mjs`, `scripts/locatie.mjs`, de vier migraties hierboven. Gelezen, deels: `server.mjs` (116-118, 223, 227, 238-242, 267, 276, 280-306, 316, 323, 1071-1085, 1187-1198, 1252-1258, 1330-1348, 1404-1444, 2205-2224 en de regels die zoeken op `werknemer`, `locatie`, `aanwezig` en `seintje` oplevert); `portaal/portaal.js` (1755-1945, 2795-2802); `push.mjs` (13, 16, 100-130); `app.js` (3124, 5086-5092, 7345-7352, 7512-7520, 7868-7871, 8370-8392); `index.html` (425-432, 1884); `dzt-schil.js` (686-701, 857); `dag/routes.mjs` (30, 1044-1066); `kantoorscherm/routes.mjs` (24, 72-86); `fit/routes.mjs` (17); `backup.mjs` (28); `herstart.mjs` (48, 55); `achtergrond.mjs` (38-46, 99-104); `mail/planblok.mjs` (33, 70); `agenda.mjs` (271, 286); de toetsbestanden (koppen van de blokken); `CLAUDE.md` (136-168, 1045-1050, 1101-1128, 3405-3428); `docs/plan-locatie-assistent.md` (§0.4, §0.7, §0.14, §0.15 en de koppen). Niet gelezen: `docs/aanwezigheid-iphone.md`, `push.mjs` buiten de genoemde regels (`stuurPush`, `commandLink`), `vandaag/todo.mjs` (`naarTodo`), `hulp.mjs` (`vlag`, `eis`), de stijl van het scherm Werknemers, `wieiswaar/routes.mjs` buiten de regels 1-21, de plannen buiten de repo.

## Wie mag wat

Er zijn geen rechten per rol in deze module; alles hangt aan de eigenaar of aan een sleutel.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`) | Het bord lezen; de chip en de rust; het belletje en de herinnering ontvangen | `fit/routes.mjs:17`, `werknemers/routes.mjs:93`, `locatie/routes.mjs:21`, `werknemers/routes.mjs:116`, `locatie/herinnering.mjs:44`, `server.mjs:316` (adres niet overgenomen) |
| Het agent-account (`ik.agent`) | Geen bord | `werknemers/routes.mjs:93` |
| Een lokale identiteit (`ik.lokaal`) | Geen chip; het bord kijkt hier niet naar | `locatie/routes.mjs:21` |
| `ik.command` op het portaal | Het scherm Werknemers en het menu openen; de gegevens krijgt alleen de eigenaar | `portaal/portaal.js:2801`, `dzt-schil.js:687` |
| `isEigenaar()` in Command | Het scherm vraagt de chip alleen dan op; vergelijkt met een vast e-mailadres | `locatie/scherm.js:25`, `app.js:3124` (adres niet overgenomen) |
| Een werkplek met een actieve sleutel | Seinen sturen; alleen de eigen sessies zetten | `werknemers/routes.mjs:21-30`, `werknemers/routes.mjs:38` |
| Een toestel met een actieve sleutel | Seintjes sturen; de ene stand zetten | `locatie/routes.mjs:34-44` |
| De rol eigenaar in de database (de scripts) | Sleutels maken en intrekken, vlaggen en beleid zetten | `scripts/werknemers.mjs:19`, `scripts/locatie.mjs:25`, `migraties/1293-werknemers.sql:54-59`, `migraties/701-locatie-aanwezig.sql:23-24` |

## Functionaliteiten

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| WNL-01 | Een werkplek inrichten: sleutel en schakelaars | aan (script op de server) | [wnl-01](functionaliteiten/wnl-01-een-werkplek-inrichten-sleutel-en-schakelaars.md) |
| WNL-02 | De hook van Claude Code stuurt een sein | aan waar de hook staat; installatie `[onbekend]` | [wnl-02](functionaliteiten/wnl-02-de-hook-van-claude-code-stuurt-een-sein.md) |
| WNL-03 | Het portaal ontvangt een sein | achter `werknemers` (true) | [wnl-03](functionaliteiten/wnl-03-het-portaal-ontvangt-een-sein.md) |
| WNL-04 | De stand van een sessie volgen | aan | [wnl-04](functionaliteiten/wnl-04-de-stand-van-een-sessie-volgen.md) |
| WNL-05 | Het bord lezen | aan | [wnl-05](functionaliteiten/wnl-05-het-bord-lezen.md) |
| WNL-06 | Altijd een volgende stap | aan | [wnl-06](functionaliteiten/wnl-06-altijd-een-volgende-stap.md) |
| WNL-07 | Signalen Stil en Te groot | aan | [wnl-07](functionaliteiten/wnl-07-signalen-stil-en-te-groot.md) |
| WNL-08 | Achtergrondcollega's van vandaag | aan | [wnl-08](functionaliteiten/wnl-08-achtergrondcollegas-van-vandaag.md) |
| WNL-09 | Het scherm Werknemers op het portaal | aan | [wnl-09](functionaliteiten/wnl-09-het-scherm-werknemers-op-het-portaal.md) |
| WNL-10 | Een antwoord kopiëren en de sessie openen | aan | [wnl-10](functionaliteiten/wnl-10-een-antwoord-kopieren-en-de-sessie-openen.md) |
| WNL-11 | Het belletje bij Wacht op jou | achter `werknemers.belletje` (false) | [wnl-11](functionaliteiten/wnl-11-het-belletje-bij-wacht-op-jou.md) |
| WNL-12 | Sessies opruimen na 30 dagen | aan (taak `opruimen`) | [wnl-12](functionaliteiten/wnl-12-sessies-opruimen-na-30-dagen.md) |
| WNL-13 | Een toestel inrichten en de schakelaars van locatie zetten | aan (script op de server) | [wnl-13](functionaliteiten/wnl-13-een-toestel-inrichten-en-de-schakelaars-van-locatie.md) |
| WNL-14 | Het seintje ontvangen | achter `aanwezig` (`uit`) | [wnl-14](functionaliteiten/wnl-14-het-seintje-ontvangen.md) |
| WNL-15 | De stand bepalen: thuis, kantoor of weg | achter `aanwezig` (`uit`) | [wnl-15](functionaliteiten/wnl-15-de-stand-bepalen-thuis-kantoor-of-weg.md) |
| WNL-16 | Rust en het dempen van werkpushes | alleen bij `aanwezig` = `aan` (begint `uit`) | [wnl-16](functionaliteiten/wnl-16-rust-en-het-dempen-van-werkpushes.md) |
| WNL-17 | De chip op Vandaag | achter `aanwezig` (`uit`); in `schaduw` met "(proef)" | [wnl-17](functionaliteiten/wnl-17-de-chip-op-vandaag.md) |
| WNL-18 | De avondstand op Vandaag | alleen bij `aanwezig` = `aan` (begint `uit`) | [wnl-18](functionaliteiten/wnl-18-de-avondstand-op-vandaag.md) |
| WNL-19 | De herinnering bij aankomst op kantoor | achter `kantoor.herinnering` (`aan`), `todo.postgres` (false) en `aanwezig` (`uit`) | [wnl-19](functionaliteiten/wnl-19-de-herinnering-bij-aankomst-op-kantoor.md) |
| WNL-20 | De stand opruimen | aan (taak `locatie-opruimen`) | [wnl-20](functionaliteiten/wnl-20-de-stand-opruimen.md) |
| WNL-21 | De stand voor andere modules | achter `aanwezig` (`uit`) | [wnl-21](functionaliteiten/wnl-21-de-stand-voor-andere-modules.md) |

Routes van deze module: `POST /api/werknemers/sein` (WNL-03), `GET /api/werknemers` (WNL-05, met WNL-06, WNL-07, WNL-08), `POST /api/seintje` (WNL-14), `GET /api/aanwezig` (WNL-17, WNL-18).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Regels en grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/locatie.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/werknemers.mjs` | `uitrol-en-bewaking` | 1 | 1 |
