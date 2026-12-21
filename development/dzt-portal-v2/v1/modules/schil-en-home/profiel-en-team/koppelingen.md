# Profiel en team: koppelingen

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| `server` | `eis`, `isId`, `audit`, `mag`, `vlag`, `inKring`, `KRING_SQL` uit `hulp.mjs`; de router, de paden per host, `ZONDER_BON`, `STATISCH` | `profiel/routes.mjs:9`, `team/jedag.mjs:17`, `server.mjs:267-268`, `server.mjs:1116`, `server.mjs:1232-1234` |
| `identiteit` | De sloten per rol (`STAGIAIR_ROUTES`, het slot van `kantoorscherm`) en `isFitEigenaar` voor de eigenaar | `server.mjs:327-337`, `server.mjs:1571-1576`, `team/jedag.mjs:18` |
| `learning` | Het schema `learning` met RLS (`inLearning`, `learning.zicht`), het dagplan van de stagiair (`dagplan`, `heeftDagplan`, `isWerkdag`, `taakIn`), de voortgang via `GET /api/learningstatus`, `dagNL` en `plus` uit de leermotor | `team/jedag.mjs:19-23`, `team/jedag.mjs:115`, `team/jedag.mjs:231`, `server.mjs:642` |
| `uren` | `agendaSuggesties`, `fysiekePlek`, `REIS`; de tabellen `uur` en `uur_week`; het urenvoorstel uit een afgevinkt ticket; het aan- en uitzetten van de seizoensmelding per toestel (`POST /api/urenpush`) | `team/jedag.mjs:24`, `kantoorscherm/aanwezig.mjs:17`, `wieiswaar/routes.mjs:24`, `uren.mjs:626-629`, `urenapp/routes.mjs:432-446` |
| `service` | Het open werk (`leesOpenWerk`, `perPersoon`, `werkHref`), `wachtOpJou`, `groep`, `DICHT`; de tabel `werkitem`; de issues van Service via `service()` | `team/jedag.mjs:20-21`, `wieiswaar/routes.mjs:25-26`, `seizoen/routes.mjs:8`, `server.mjs:640` |
| `vandaag-en-dag` | `PRIVESPORT`, `isReisinfo`, `klantVan`, `FILE_MIN`, `dagVan` (`agenda.mjs`), de agenda per persoon, `vertrek.doel` en `vertrek.meet` voor de reistijd | `team/jedag.mjs:25-27`, `kantoorscherm/routes.mjs:22`, `kantoorscherm/aanwezig.mjs:16`, `wieiswaar/routes.mjs:23`, `server.mjs:939` |
| `mail-naar-werk` | `VRIJ` en `feestdag` uit `mail/planblok.mjs` | `kantoorscherm/aanwezig.mjs:18` |
| `mail-weging-en-concepten` | `vraagClaudeCli` voor de ronde van de moeilijkheid | `server.mjs:1941` |
| `werknemers-en-locatie` | Het wifi-seintje van de eigenaar: `huidig`, `locatie_aanwezig`, `locatie_beleid` | `kantoorscherm/routes.mjs:24`, `kantoorscherm/routes.mjs:75-81` |
| `verlof` | `metVerlof`: wie vandaag goedgekeurd verlof heeft | `wieiswaar/routes.mjs:27`, `wieiswaar/routes.mjs:112` |
| `achtergrond-en-ai` | `stuurPush` en het raamwerk van de taken (`elke`, de lijst `SOORT`) | `seizoen/push.mjs:10`, `achtergrond.mjs:40`, `achtergrond.mjs:47` |
| `klanten` | De tabellen `klant` en `dossier_item` | `team/jedag.mjs:118`, `team/jedag.mjs:122` |
| `project-documenten` | `projectdoc` met de soort `toegang` | `kantoorscherm/routes.mjs:115` |
| `kantoor-hulp` | De check-in van de week als bron van punten (`feedback` met soort `week`) | `migraties/1223-checkin.sql:61` |
| `zoeken-en-inbox` | De melding in de inbox bij nieuws van een mens (trigger `nieuws_inbox`) | `migraties/1105-inbox-breed.sql:65-70` |

## Wat andere modules van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| `chat-en-teambord` | `leesTeamVandaag`, `standVan`, `buitenWerktijd`, `maandagVan`, `zakelijkeAfspraken` | `teambord/routes.mjs:18-20` |
| `assistent-en-gesprek` (Vraag DZT van oktober, `kantoor/vraag.mjs`; tot 21 december 2026 bij kantoor-motor) | `jedag.voor` voor de context van een vraag | `kantoor/vraag.mjs:115`, `server.mjs:646` |
| `hr-en-offboarding` | `seizoenStand`, `kwartaalVan` | `hr/cijfers.mjs:9`, `hr/cijfers.mjs:60` |
| `marketing-en-content` | `fotoSoort` | `marketing/routes.mjs:15`, `marketing/routes.mjs:143` |
| `uren` | `seizoenPushStand` in `GET /api/urenpush` | `urenapp/routes.mjs:20`, `urenapp/routes.mjs:434` |
| `server` | `watchtower` in `GET /api/ik` via `jedag.magTeam` | `server.mjs:675` |
| `schil` | `GET /api/profiel` voor de avatar in de kop, `GET /api/profielen` voor foto's in het zoekvenster | `dzt-schil.js:715`, `dzt-schil.js:1263` |
| `werk-scherm` | `GET /api/profielen` voor foto's bij namen | `werk/scherm.js:1728`, `werk/scherm.js:5028` |

## Schermen: waar het werk van deze module wordt getoond

| Scherm | Bestand van | Wat van deze module | Vindplaats |
|---|---|---|---|
| Het portaal: `#profiel`, `#profiel/<id>`, `#team`, `#wieiswaar` | module `home` (`portaal/portaal.js`) | PRF-01 tot en met PRF-05, PRF-22 | `portaal/portaal.js:1300-1498` |
| Het portaal: Home | module `home` | De kaart van de eigen stand, het paneel Nieuws, het paneel Seizoen | `portaal/portaal.js:1213-1230`, `portaal/portaal.js:463-464`, `portaal/portaal.js:455-462` |
| Command: `#jedag`, `#team`, de kaart van het seizoen | module `command` (`app.js`) | PRF-07 tot en met PRF-14, PRF-25 | `app.js:1305-1570`, `app.js:3814-3823` |
| Werk: `#seizoen`, de regel op Mijn werk, het veld Moeilijkheid | module `werk-scherm` (`werk/scherm.js`) | PRF-25, PRF-27, PRF-28 | `werk/scherm.js:4801-4856` |
| De schil: avatar, menu | module `schil` (`dzt-schil.js`) | PRF-06, de ingangen | `dzt-schil.js:590-602`, `dzt-schil.js:684`, `dzt-schil.js:950-962` |

Schermen van andere modules binnen een scherm van deze module:

- Op `#team` in het portaal staat onder elk profiel het teambord, met de eigen modus, de sync en de supportdienst (`portaal/portaal.js:1413-1448`): module `chat-en-teambord`.
- Op `#profiel` staan de kaarten Dit toestel en Meldingen op dit toestel (`portaal/portaal.js:1335-1344`, `portaal/portaal.js:1232`): module `home`. De kaart Meldingen zet een toestel aan voor de soorten uren, werk en seizoen via `POST /api/urenpush` (`portaal/portaal.js:1210`, `portaal/portaal.js:1268`).
- Op `#jedag` in Command staan blokken van Learning, Uren, Vraag DZT en Feedback (`app.js:1307-1316`, `app.js:1383-1435`).
- Op `#team/<id>` in Command staan knoppen van Learning voor het dagplan van een stagiair en de knop Open de week van Uren (`app.js:1537-1556`).
- Het scherm `/tekst` waar de knop in de kop sinds 14 december 2026 naartoe gaat hoort bij de module `vandaag-en-dag` (`dzt-schil.js:1007-1013`, `server.mjs:1233`).

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| De Google-agenda van elke collega, via de functie `agenda` van de server | lezen | `team/jedag.mjs:105`, `kantoorscherm/routes.mjs:93` |
| De issues van Service, via `linear()` (de server geeft `service()` mee) | lezen | `team/jedag.mjs:106`, `server.mjs:640` |
| Een taalmodel voor de moeilijkheid, via `vraagClaudeCli` | titel en begin van de omschrijving erheen, een niveau terug | `server.mjs:1941`, `seizoen/routes.mjs:95` |
| Web Push naar het toestel van de gebruiker | de tekst met plaats en punten erheen | `seizoen/push.mjs:51` |
| Een bron voor Wie is waar (in het commentaar: DZT Pand voor de kantoorwifi, later UniFi voor VPN) | een sein naar het portaal | `server.mjs:1432-1438`, `wieiswaar/routes.mjs:121` |
| Google Routes voor de reistijd, via de meting van de dag | lezen, door een andere module | `kantoorscherm/routes.mjs:14-17` (commentaar) `[alleen documentatie]` |

## Claude (MCP)

In `inventaris/mcp-tools.md` staat geen tool die bij de bestanden van deze module hoort. De tool `dashboard_lezen` (`mcp-tools.mjs:112`, `urenmcp/mcp.mjs:1121`) heeft dezelfde naam als het dashboard maar is niet in de bestanden van deze module gevonden; of hij iets van deze module leest is niet nagegaan `[onbekend]`.
