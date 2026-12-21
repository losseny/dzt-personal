# Profiel en team: gegevens

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De migratie van een tabel van een andere module komt uit [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md); die migraties zijn niet gelezen, behalve waar een regelnummer staat.

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `profiel` | Per gebruiker: `functie`, `telefoon`, `over_mij`, `specialismen`, `foto` (bytea), `foto_type`, `foto_op`, `gewijzigd` | `migraties/1115-profiel.sql:4` | geschreven door `profiel/routes.mjs`; gelezen door `profiel/routes.mjs` en `seizoen/routes.mjs:40-41` |
| `seizoen` | Per kwartaal (`2026-Q4`) de beloning | `migraties/1086-seizoen.sql:22` | `seizoen/routes.mjs:58`, `seizoen/routes.mjs:68` |
| `seizoen_punt` (view) | Eén regel per gebeurtenis die punten geeft: `gebruiker_id`, `bron`, `sleutel`, `punten`, `op` | `migraties/1086-seizoen.sql:29`; opnieuw gemaakt in `migraties/1110-seizoen-learning.sql:4`, `1137-stagepool.sql`, `1151-projectstap-enige-taak.sql` en `migraties/1223-checkin.sql:20` | gelezen door `seizoen/routes.mjs:28`; via `seizoenStand` ook door `seizoen/push.mjs:37` en `hr/cijfers.mjs:60` |
| `seizoen_push` | Per gebruiker en week de stand van de wekelijkse melding | `migraties/1087-seizoen-push.sql:7` | `seizoen/push.mjs:35`, `seizoen/push.mjs:42`, `seizoen/push.mjs:58` |
| `aanwezig_zelf` | Per gebruiker één rij: `dag`, `stand`, `op` | `migraties/1327-aanwezig-zelf.sql:5` | `kantoorscherm/routes.mjs:83`, `kantoorscherm/routes.mjs:144-146` |
| `wieiswaar_stand` | Per gebruiker de dag waarop een bron op kantoor (`kantoor`) of via VPN (`vpn`) meldde | `migraties/1480-wie-is-waar.sql:8` | gelezen in `wieiswaar/routes.mjs:108`; geschreven in `wieiswaar/routes.mjs:155-156` en `wieiswaar/beheer.mjs:25` |
| `wieiswaar_bron` | De bronnen: `label`, `hash` (SHA-256 van de sleutel), `actief` | `migraties/1480-wie-is-waar.sql:14` | gelezen in `wieiswaar/routes.mjs:142`; geschreven in `wieiswaar/beheer.mjs:16`, `wieiswaar/beheer.mjs:19` |

## Kolommen van deze module op tabellen van een ander

| Tabel en kolom | Wat | Migratie | Gebruikt door |
|---|---|---|---|
| `werkitem.klaar_op`, `werkitem.moeilijkheid`, `werkitem.moeilijkheid_door`, trigger `werkitem_klaar_op` | Wanneer een item dicht ging en de moeilijkheid met wie hem zette | `migraties/1086-seizoen.sql:7-18` | `seizoen/routes.mjs:74`, `seizoen/routes.mjs:87-88`, `seizoen/routes.mjs:102`, de view |
| `push_toestel.seizoen` | Of dit toestel de seizoensmelding wil | `migraties/1087-seizoen-push.sql:5` | gelezen in `seizoen/push.mjs:33-34`, `seizoen/push.mjs:48-49`; gezet door de module `uren` (`urenapp/routes.mjs:442`) |
| `gebruiker.rol` met de waarde `kantoorscherm` | De rol van het schermaccount | `migraties/1196-kantoorscherm.sql:5-6` | `server.mjs:1572`, `kantoorscherm/routes.mjs:60` |
| `feature_flag` met de sleutel `wieiswaar.wifi:<id>` | De kantoorwifi per collega | geen rij in een migratie (`migraties/1480-wie-is-waar.sql:7`) | `wieiswaar/routes.mjs:109`, `wieiswaar/routes.mjs:153`, `wieiswaar/beheer.mjs:23-24` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Wat deze module ermee doet | Gemaakt in (migratie) | Vindplaats |
|---|---|---|---|
| `learning.dagtaak` | Afgevinkte tickets van het dagplan: lezen, schrijven en wissen | `migraties/995-dagplan.sql:6` | `team/jedag.mjs:67`, `team/jedag.mjs:260`, `team/jedag.mjs:264` |
| `learning.nieuws` | Nieuws lezen en plaatsen | `migraties/1015-nieuws-doel.sql:8` | `team/jedag.mjs:93-95`, `team/jedag.mjs:216-217` |
| `learning.nieuws_gelezen` | Wie welk bericht las | `migraties/1015-nieuws-doel.sql:20` | `team/jedag.mjs:94`, `team/jedag.mjs:152`, `team/jedag.mjs:203` |
| `learning.doel` | Het doel van de week | `migraties/1015-nieuws-doel.sql:30` | `team/jedag.mjs:97`, `team/jedag.mjs:232-233`, `team/jedag.mjs:242` |
| `learning.profiel` | Wie wie begeleidt en de startdatum | `[onbekend]` (niet opgezocht) | `team/jedag.mjs:133`, `team/jedag.mjs:171-173` |
| `gebruiker` | De kring, naam, e-mail, rol, `uren_week` | `001-basis.sql` | onder meer `profiel/routes.mjs:40-42`, `team/jedag.mjs:147`, `kantoorscherm/routes.mjs:95` |
| `klant` | Klantnamen herkennen; `actief` en `demo` | `001-basis.sql` | `team/jedag.mjs:118`, `wieiswaar/routes.mjs:111`, `kantoorscherm/routes.mjs:118-119` |
| `dossier_item` | Open afspraken per klant van de week | `1007-klantdossier.sql` | `team/jedag.mjs:122-123` |
| `uur`, `uur_week` | Uren van de week op de watchtower; of iemand vandaag uren schreef; de punten | `001-basis.sql`, `009-uren-week.sql` | `team/jedag.mjs:146-151`, `wieiswaar/routes.mjs:110`, `migraties/1223-checkin.sql:36-44` |
| `werkitem` | Prio-tickets op het dashboard; de moeilijkheid; de punten | `1020-werk.sql` | `kantoorscherm/routes.mjs:114-120`, `seizoen/routes.mjs:74`, `migraties/1223-checkin.sql:22-28` |
| `project`, `projectdoc` | De documentatie en de toegangen bij een ticket | `001-basis.sql`, `1138-projectdoc.sql` | `kantoorscherm/routes.mjs:115-118` |
| `projectstap`, `learning.stuk`, `learning.inlevering`, `learning.extra`, `feedback` | Bronnen van punten in de view | `1046-projectsoort.sql`; `[onbekend]` voor de drie van Learning; `1062-feedback.sql` | `migraties/1223-checkin.sql:26-61` |
| `locatie_aanwezig`, `locatie_beleid` | Het wifi-seintje van de eigenaar | `701-locatie-aanwezig.sql` | `kantoorscherm/routes.mjs:77-78` |
| `push_toestel`, `app_users` | Toestellen voor de melding | `117-push-vraag.sql`, `101-mail-basis.sql` | `seizoen/push.mjs:33-35`, `seizoen/push.mjs:48-54` |
| `feature_flag` | De flags van [flags en instellingen](flags-en-instellingen.md) | `006-koppelingen-en-flags.sql` | via `vlag` in `seizoen/push.mjs:15`, `wieiswaar/routes.mjs:153`; rechtstreeks in `wieiswaar/routes.mjs:109` |
| `audit_event` | De audit van profiel, nieuws en doel | `004-audit-en-idempotentie.sql` | via `audit` in `profiel/routes.mjs:47`, `profiel/routes.mjs:72`, `profiel/routes.mjs:84`, `team/jedag.mjs:219`, `team/jedag.mjs:236` |

Het open werk (`leesOpenWerk`) en het verlof (`metVerlof`) leest de module via functies van andere modules; welke tabellen die raken is niet nagegaan `[onbekend]`.

## Eenheden en vaste afspraken

- Punten zijn hele getallen (`seizoen/routes.mjs:29-39`).
- Een seizoen is een kwartaal met de sleutel `JJJJ-Qn`; het begin en het eind (de eerste dag erna) zijn datums in Nederlandse tijd (`seizoen/routes.mjs:18-22`, `migraties/1086-seizoen.sql:23`).
- Een week is de datum van de maandag (`team/jedag.mjs:33`, `migraties/1015-nieuws-doel.sql:33`); in `seizoen_push.week` staat de datum van de dag van de ronde; dat is een maandag (`seizoen/push.mjs:31-32`).
- Tijd van een taak in hele minuten (`team/jedag.mjs:259`).
- De foto in bytes, hooguit 5242880 (`migraties/1115-profiel.sql:10`); het stempel van de foto is `foto_op` in milliseconden als tekst (`profiel/routes.mjs:13`).
- Tijden op de schermen als `uu:mm` in de tijdzone `Europe/Amsterdam` (`kantoorscherm/aanwezig.mjs:24`, `wieiswaar/routes.mjs:33`).
- De stand van de eigen keuze en van een bron geldt per dag: er staat een datum, geen tijd (`migraties/1327-aanwezig-zelf.sql:7`, `migraties/1480-wie-is-waar.sql:10-11`).
