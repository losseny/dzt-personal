# Ritten en reiskosten: gegevens

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `rit` | Eén antwoord per agendapunt of per dag: datum, `agenda_id`, `agenda_titel`, `bestemming`, `project_id`, `vervoer`, `betaald`, `km_hm`, `kosten_cent`, `notitie`, `row_version`; later `export_id`, `km_tarief_cent`, `vergoeding_cent`, `amex_id`, `reis`, `doel` | `016-ritten.sql:4`; kolommen in `017-ritten-export-factuur-amex.sql:16-19`, `017-ritten-export-factuur-amex.sql:59`, `1185-reisrij.sql:7`, `1187-rit-doel.sql:5`; CHECK's in `601-rit-betaalwijzen.sql:5-13`, `1154-rit-vliegtuig.sql:3-4`; index op project in `1351-verbeterpunten-indexen-2.sql:7` | geschreven door `ritten.mjs`; ook door `urenapp/routes.mjs` en `server.mjs:728` (module Uren); gelezen door `ritten.mjs`, `ritnalopen.mjs`, `reiskosten.mjs` en door andere modules (zie [koppelingen](koppelingen.md)) |
| `rit_tarief` | Km-vergoeding per vervoer met ingangsdatum, alleen toevoegen | `016-ritten.sql:30`; trigger `016-ritten.sql:38` | `ritten.mjs`; gelezen via `TARIEF_OP` door `urenapp/routes.mjs` en `payroll/payroll.mjs` |
| `rit_export` | Een batch voor de salarisadministratie: tot, aantal, totaal, wie maakte en wie verwerkte | `017-ritten-export-factuur-amex.sql:6` | `ritten.mjs` |
| `rit_doorbelasting` | Km-tarief voor de klant met ingangsdatum, alleen toevoegen | `017-ritten-export-factuur-amex.sql:22`; trigger `017-ritten-export-factuur-amex.sql:29` | `ritten.mjs`; gelezen via `DOORBELAST_OP` door `reiskosten.mjs` en via `openRitten` door `facturen.mjs` |
| `amex_import` | Een ingelezen Amex-bestand: naam, regels, nieuw, door | `017-ritten-export-factuur-amex.sql:40` | geschreven door `ritten.mjs`; ook gebruikt door `amex/` (module Bank en AMEX) |
| `amex_transactie` | Een afschrijving: sleutel, datum, omschrijving, bedrag, kaartlid, referentie; later soort, project, land, btw-soort, categorie | `017-ritten-export-factuur-amex.sql:48`; kolommen in `022-geld-categorieen.sql:20`, `1291-amex-maand.sql:4-10`, `1329-amex-voorstel.sql:4-7` | ingevoegd door `ritten.mjs`; gelezen door `ritten.mjs`, `reiskosten.mjs`; ingedeeld door `amex/` (module Bank en AMEX) |
| `gebruiker_vertrekadres` | Het vertrekadres per medewerker (4 tot 200 tekens) met `row_version` | `024-vertrekadres.sql:5` | `vertrekadres.mjs`; gelezen door `mail/planblok.mjs:276` |
| `reis` | Een buitenlandreis: persoon, van, tot, plaatsen, project, afgehandeld, code, todo, werkblok | `1270-reiskosten-buitenland.sql:15`; kolom `project_id` in `1276-reis-plek-project.sql:7` | `reiskosten.mjs`; ook `amex/` |
| `reis_boeking` | Een herkende boeking uit de mail: bron (mail-id), persoon, mailbox, soort, data, plaats, naam, nummer, bedrag of munt, Amex, passagiers, geannuleerd, reis | `1270-reiskosten-buitenland.sql:31` | `reiskosten.mjs`; ook `amex/` |
| `reis_plek` | Per persoon en plaats (kleine letters) het project | `1276-reis-plek-project.sql:8` | gelezen door `reiskosten.mjs`; geschreven door `declaraties.mjs:105-106` |
| `reis_gepland` | Een geplande reis per project met schatting | `1325-reiskosten-tab.sql:11` | `reiskosten.mjs` |

## Kolommen van deze module op tabellen van andere modules

| Tabel en kolom | Wat | Migratie | Door |
|---|---|---|---|
| `project.reisbudget_cent`, `project.reisuur_cent`, `project.reiskosten_opslag_bp` | Reisbudget, reisuurtarief en opslag in basispunten | `1275-reisbudget-verslag-web.sql:10`, `1292-reisuur-tarief.sql:3`, `1292-reisuur-tarief.sql:10` | `reiskosten.mjs`, `ritten.mjs:64` |
| `declaratie.rit_id` | Parkeerbon bij een rit | `028-rit-parkeerbon.sql:4` | `ritten.mjs:48-49`, `ritten.mjs:190-191` |
| `declaratie.export_id`, `declaratie.amex_id`, `declaratie.vergoeding_cent` | Zelfde export en Amex-koppeling als ritten | `019-declaraties.sql:18`, `019-declaraties.sql:20` | `ritten.mjs:138`, `ritten.mjs:338`, `ritten.mjs:431` |
| `declaratie.concept`, `declaratie.bron`, `declaratie.reis_id` | Concept uit een reis, idempotent op bron | `1270-reiskosten-buitenland.sql:10`, `1270-reiskosten-buitenland.sql:13`, `1270-reiskosten-buitenland.sql:28` | `reiskosten.mjs:149-151` |
| `factuur_regel.rit_id` | Een rit op een factuurregel, hooguit één niet-vrije | `017-ritten-export-factuur-amex.sql:31-36` | `ritten.mjs:66`; module Facturen |
| `instelling` `reis_dagtarief` | Dagvergoeding in centen | `1270-reiskosten-buitenland.sql:53`, `1275-reisbudget-verslag-web.sql:7-8` | `reiskosten.mjs:124`, `reiskosten.mjs:256` |
| `mail_actie_beleid` `reiskosten.buitenland` | Stand van de reiskostenautomaat | `1270-reiskosten-buitenland.sql:55-60` | `reiskosten.mjs:76` |

## Alleen gelezen

| Tabel | Gemaakt in | Waarvoor |
|---|---|---|
| `uur_week` | `009-uren-week.sql:7` | Week open of goedgekeurd (`ritten.mjs:53`, `uren.mjs:39`, `reiskosten.mjs:146`) |
| `uur`, `taak`, `project`, `klant`, `gebruiker` | `001-basis.sql:57`, `001-basis.sql:26`, `001-basis.sql:35`, `001-basis.sql:16`, `001-basis.sql:5` | Reisuren, dagen zonder rit, namen (`ritnalopen.mjs:46-51`, `ritten.mjs:264-269`, `reiskosten.mjs:207-211`) |
| `declaratie` | `019-declaraties.sql:4` | Bonnen in overzicht, export en reiskosten (`ritten.mjs:270-273`, `ritten.mjs:158-163`, `reiskosten.mjs:199-201`) |
| `factuur_regel` | `011-facturen.sql:52` | Doorbelast of niet (`ritten.mjs:66`, `reiskosten.mjs:200`, `hulp.mjs:85`) |
| `plek` | `1185-reisrij.sql:16` | Naam naar adres voor de route (`vertrekadres.mjs:85`) |
| `instelling` `bedrijf` | `011-facturen.sql:16` | Het kantooradres (`vertrekadres.mjs:79`) |
| `mail_messages`, `mail_threads`, `mailbox_grants`, `app_users` | `101-mail-basis.sql:31`, `101-mail-basis.sql:17`, `101-mail-basis.sql:11`, `101-mail-basis.sql:1` | Boekingen uit de mail (`reiskosten.mjs:82-87`, `reiskosten.mjs:100`) |
| `audit_event` | `004-audit-en-idempotentie.sql:3` | Via `audit` (zie [regels en grenzen](regels-en-grenzen.md)) |

## Eenheden en vaste afspraken

- Afstand in hectometers: 42,5 km = 425 (`migraties/016-ritten.sql:14`); een rit is heen en terug samen (`ritten.mjs:7`).
- Bedragen in hele centen; in JSON als tekst (`ritten.mjs:22`, `ritten.mjs:188`); tarieven per km in hele centen als getal (`ritten.mjs:444`).
- Km-bedrag = (hm × cent + 5) / 10 in gehele getallen, dus afgerond op hele centen (`ritten.mjs:51`).
- Opslag in basispunten: 1000 = 10 procent (`reiskosten.mjs:179`, `migraties/1292-reisuur-tarief.sql:10`).
- Een geldend tarief is het laatst ingegane op of voor de datum (`ritten.mjs:54`, `ritten.mjs:144`).
- Datums in Nederlandse tijd voor vandaag en de daglimiet (`ritten.mjs:315`, `vertrekadres.mjs:94`, `reiskosten.mjs:79`).
- De migraties `1275` en `1292` zetten waarden op een project met een vaste naam en `1276` vult `reis_plek` voor een vast e-mailadres (`migraties/1275-reisbudget-verslag-web.sql:11`, `migraties/1292-reisuur-tarief.sql:4`, `migraties/1292-reisuur-tarief.sql:11`, `migraties/1276-reis-plek-project.sql:16-25`; namen niet overgenomen).
