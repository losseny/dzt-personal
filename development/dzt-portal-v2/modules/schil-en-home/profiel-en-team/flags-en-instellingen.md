# Profiel en team: flags en instellingen

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `seizoen.push` | Aan: de wekelijkse seizoensmelding wordt verstuurd | false | `migraties/1087-seizoen-push.sql:16`, `seizoen/push.mjs:13-15` |
| `seizoen.push.schaduw` | Met `seizoen.push` uit: alleen vastleggen wie een melding zou krijgen | true | `migraties/1087-seizoen-push.sql:17`, `seizoen/push.mjs:13-15` |
| `wieiswaar.wifi:<id>` | Per collega: of een sein voor `kantoor` van een bron voor hem telt | geen rij in een migratie; bestaat niet is uit | `migraties/1480-wie-is-waar.sql:7`, `wieiswaar/routes.mjs:30`, `wieiswaar/routes.mjs:153`, `wieiswaar/beheer.mjs:23-24` |

De stand van deze flags in productie is `[onbekend]`.

Van een andere module, wel van invloed: het beleid `aanwezig` in `locatie_beleid` bepaalt of het wifi-seintje van de eigenaar meetelt (`kantoorscherm/routes.mjs:77-78`); `ik.teambord` bepaalt of `#team` het teambord toont (`portaal/portaal.js:1413`).

## Rechten en rollen die als schakelaar werken

| Wat | Vindplaats |
|---|---|
| Het recht `nieuws.schrijven` (in de migratie aan `techlead`) | `migraties/1015-nieuws-doel.sql:54`, `team/jedag.mjs:207` |
| Het recht `werk.gebruiken` voor het dashboard | `kantoorscherm/routes.mjs:60` |
| De rol `techlead` voor de triage en de moeilijkheid | `team/jedag.mjs:126`, `seizoen/routes.mjs:72` |
| De rol `kantoorscherm` | `server.mjs:364-366` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Profiel: functie, telefoon, over mij, een specialisme, aantal specialismen | 80, 30, 400, 30 tekens; 8 | `profiel/routes.mjs:11` |
| Profielfoto op de server | 5 MB; JPEG, PNG of WebP | `profiel/routes.mjs:11`, `profiel/routes.mjs:16-22` |
| Profielfoto in de browser | 256 bij 256 pixels, JPEG; een bestand tot 25 MB | `portaal/portaal.js:1285-1290` |
| Cache van de profielfoto | `private, max-age=86400` | `profiel/routes.mjs:95` |
| Zakelijke afspraak | begint voor 18:00 en eindigt uiterlijk 18:00 | `team/jedag.mjs:46` |
| Schatting van een ticket op het dagplan | 60 minuten | `team/jedag.mjs:53` |
| Afvinken | 5 tot en met 600 minuten | `team/jedag.mjs:259` |
| Triage op het dagplan | hooguit 15 | `team/jedag.mjs:70` |
| Klanten van de week | hooguit 8; per klant 5 tickets en 5 afspraken | `team/jedag.mjs:83`, `team/jedag.mjs:86`, `team/jedag.mjs:124` |
| Nieuws | de laatste 5; titel 200, tekst 2000 tekens; dubbel binnen 2 minuten | `team/jedag.mjs:95`, `team/jedag.mjs:210-211`, `team/jedag.mjs:216` |
| Doel van de week | 300 tekens | `team/jedag.mjs:226` |
| Dashboard | prioriteit 1 en 2; hooguit 40 tickets | `kantoorscherm/routes.mjs:119-120` |
| Werktijd voor de stand | 08:00 tot 18:00, niet in het weekend of op een feestdag | `kantoorscherm/aanwezig.mjs:21`, `kantoorscherm/aanwezig.mjs:26-29` |
| Ochtendafspraak | eindigt uiterlijk 12:00 | `kantoorscherm/aanwezig.mjs:22` |
| Wie is waar: titels onder Vandaag | hooguit 5 | `wieiswaar/routes.mjs:29` |
| Sein van een bron | 600 per uur per bron; lichaam hooguit 1024 bytes; sleutel van 43 tekens | `wieiswaar/routes.mjs:31`, `server.mjs:1436`, `wieiswaar/routes.mjs:141` |
| Label van een bron | 60 tekens | `wieiswaar/beheer.mjs:16`, `migraties/1480-wie-is-waar.sql:16` |
| Learning in het seizoen | hooguit 15 punten per week | `seizoen/routes.mjs:11` |
| Punten per gebeurtenis | zie PRF-26 | `migraties/1223-checkin.sql:20-61` |
| Ticket telt voor punten | na 7 dagen dicht | `migraties/1223-checkin.sql:25` |
| Beloning | 300 tekens | `seizoen/routes.mjs:67` |
| Ronde van de moeilijkheid | 25 items; 600 tekens omschrijving; model `haiku`; `120e3` ms | `seizoen/routes.mjs:87-88`, `server.mjs:1941` |
| Seizoensmelding | maandag 08:30 tot 11:00; één per persoon per week | `seizoen/push.mjs:32`, `seizoen/push.mjs:35` |
| Adres in de seizoensmelding | de constante `URL_SEIZOEN` | `seizoen/push.mjs:14` |

## Wat de module op het toestel bewaart

Zie [offline en toestellen](offline-en-toestellen.md).
