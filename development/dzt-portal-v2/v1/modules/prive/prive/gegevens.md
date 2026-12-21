# Privé: gegevens

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Drie eigen schema's met FORCE RLS (`personal_fit`, `personal_verbouwing`, `personal_groei`), één eigen schema zonder RLS (`finance`) en
drie tabellen in het gewone schema (`strategie_*`). De inhoud van de tabellen is niet bekeken.

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `personal_fit.programs` | Het ingelezen plan per eigenaar als JSON, met de vingerafdruk | `migraties/502-fit.sql:17` | `fit/opslag.mjs` |
| `personal_fit.sessions` | Per training het plan en de afvinkstand met versie | `migraties/502-fit.sql:33` | `fit/opslag.mjs` |
| `personal_fit.calendar_links` | Welke agenda-afspraak bij welke training hoort en de laatste waarneming | `migraties/502-fit.sql:58` | `fit/opslag.mjs` |
| `personal_fit.checkins` | Eén check-in per dag: energie, slaap, gewicht, taille, notitie, versie | `migraties/502-fit.sql:74` | `fit/opslag.mjs` |
| `personal_fit.commands` | Elke afvinkactie één keer, met vingerafdruk en antwoord | `migraties/502-fit.sql:95` | `fit/opslag.mjs` |
| `personal_fit.sync_state` | Wanneer de agenda voor het laatst gelezen is en de foutcode | `migraties/502-fit.sql:111` | `fit/opslag.mjs` |
| `personal_verbouwing.woning` | De woning (naam) per eigenaar | `migraties/602-verbouwing.sql:12` | `verbouwing/routes.mjs` |
| `personal_verbouwing.stap` | De kolommen van het bord met volgorde | `migraties/602-verbouwing.sql:19` | `verbouwing/routes.mjs` |
| `personal_verbouwing.taak` | De kaarten: titel, status, wie, datum, kosten in centen, notitie, sleutel van het toestel | `migraties/602-verbouwing.sql:28` | `verbouwing/routes.mjs` |
| `personal_groei.roadmap` | Het kompas (ik ben, waarom), één per eigenaar | `migraties/605-groei.sql:13` | `groei/routes.mjs`, `groei/rapport.mjs` |
| `personal_groei.fase` | Fasen met naam, doel, plaatje en volgorde | `migraties/605-groei.sql:21` | `groei/routes.mjs`, `groei/rapport.mjs` |
| `personal_groei.stap` | Stappen: soort, status, uitleg, afvinklijst, datum, antwoord, sleutel | `migraties/605-groei.sql:33`; kolom `antwoord` in `migraties/608-groei-antwoord.sql:4` | `groei/routes.mjs`, `groei/rapport.mjs` |
| `personal_groei.afvink` | Een gewoonte gedaan op een dag | `migraties/605-groei.sql:51` | `groei/routes.mjs`, `groei/rapport.mjs` |
| `personal_groei.leer_boek` | Eigen boeken met pijler, bestand en hoofdstukken | `migraties/607-groei-leren.sql:8` | `groei/leren.mjs` |
| `personal_groei.leer_stuk` | De leerstukken per dag met tekst, bronnen, reflectie, antwoord, oordeel, gelezen | `migraties/607-groei-leren.sql:27` | `groei/leren.mjs`, `groei/rapport.mjs` |
| `personal_groei.leer_herhaal` | De uitkomst per herhaalronde (3 of 14 dagen) | `migraties/607-groei-leren.sql:52` | `groei/leren.mjs` |
| `personal_groei.leer_vraag` | Vragen over een stuk met het antwoord van het model of een code | `migraties/609-groei-leren-vraag.sql:5` | `groei/leren.mjs`, `groei/rapport.mjs` |
| `personal_groei.rapport` | Week- en maandrapporten met tekst of code, één rij per periode | `migraties/1010-groei-rapport.sql:5` | `groei/rapport.mjs` |
| `finance.instelling` | Eén rij met doel, kansen, marge, drempel, grote uitgave, handmatig aantal, met bron per getal | `migraties/941-financien.sql:11` | `financien/routes.mjs` |
| `finance.begroting` | Begroot bedrag per maand en regel, met bron | `migraties/941-financien.sql:30` | `financien/routes.mjs` |
| `finance.poort` | De afvinkstand per voorwaarde van de investeringspoort | `migraties/941-financien.sql:40` | `financien/routes.mjs` |
| `finance.terugkerend` | Handmatige markering terugkerend per tegenpartij of klant | `migraties/941-financien.sql:47` | `financien/routes.mjs` |
| `finance.historie_import` | Elke import van de historie met sha256 en tellingen | `migraties/941-financien.sql:55` | `financien/routes.mjs` |
| `finance.historie` | Regels uit de historie (datum, bedrag, omschrijving, categorie, project) met sleutel | `migraties/941-financien.sql:63` | `financien/routes.mjs` |
| `strategie_vraag` | Vragen met advies, synthese, eerste stap, besluit, status en koppelingen | `migraties/1297-strategie.sql:26` | `strategie/routes.mjs`, `scripts/strategie.mjs` |
| `strategie_document` | Het strategiedocument en de werkwijze, per sleutel | `migraties/1297-strategie.sql:18` | `strategie/routes.mjs` (lezen), `scripts/strategie.mjs` |
| `strategie_adviseur` | Het panel met lens, bron en profiel | `migraties/1297-strategie.sql:7` | `strategie/routes.mjs` (lezen), `scripts/strategie.mjs` |

Gedeelde tabellen die deze module leest of schrijft (eigenaar is een andere module):

| Tabel | Wat deze module ermee doet | Vindplaats |
|---|---|---|
| `feature_flag` | De schakelaars lezen | `fit/routes.mjs:23`, `verbouwing/routes.mjs:40`, `groei/routes.mjs:64`, `groei/leren.mjs:516`, `financien/routes.mjs:93`, `groei/rapport.mjs:222` |
| `push_dag` | De Fit-coach schrijft één sleutel per moment per dag met het id van de zin; kolom `zin` en de soorten `fit-ochtend` en `fit-avond` in `migraties/503-fit-coach.sql:4-6` | `fit/coach.mjs:65`, `fit/coach.mjs:97`, `fit/coach.mjs:117` |
| `push_toestel`, `app_users`, `gebruiker` | Toestellen voor de push van de coach en het rapport; verlopen of gelukt markeren | `fit/coach.mjs:93`, `fit/coach.mjs:111-112`, `groei/rapport.mjs:238-239` |
| `factuur`, `klant`, `bank_transactie`, `bank_import`, `geld_categorie`, `amex_transactie`, `offerte`, `offerte_versie`, `kantoor_lead` | Bronnen van het dashboard, alleen lezen | `financien/routes.mjs:39-61` |
| `inkoopfactuur`, `bank_afschrift` | Bronnen van Financiën kort, alleen lezen | `financien/routes.mjs:106-110` |
| `deal`, `klant`, `project` | Koppeling van een strategievraag, alleen lezen | `strategie/routes.mjs:17`, `strategie/routes.mjs:23` |
| `klant` | Klantnamen als verboden woorden voor de leerbatch en het rapport | `groei/leren.mjs:404`, `groei/rapport.mjs:108` |
| `audit_event` | Het rapport leest de actiecodes van de eigenaar; Financiën en Strategie schrijven audit | `groei/rapport.mjs:118-121`, `financien/routes.mjs:134`, `strategie/routes.mjs:59` |
| `board_tip` | Het rapport leest de tips van de periode | `groei/rapport.mjs:122` |

## Eenheden en vaste afspraken

- Geld in hele centen: `kosten_cent` als tekst van hooguit twaalf cijfers in Verbouwing (`verbouwing/routes.mjs:32`); in Financiën als
  BigInt, naar buiten als tekst (`financien/kern.mjs:2`); de marge in basispunten (`financien/routes.mjs:128`).
- Datums als `JJJJ-MM-DD`, dagen in de tijdzone Europe/Amsterdam (`groei/routes.mjs:27`, `fit/kern.mjs:15-19`, `financien/routes.mjs:22`).
- Optimistische vergrendeling met `row_version` (Verbouwing, Groei, Strategie) of `version` (Fit); een nieuw item draagt een uuid van het
  toestel (`sleutel`) zodat dubbel opslaan één rij blijft (`migraties/602-verbouwing.sql:27`, `groei/routes.mjs:92`).
- `owner_id` is het e-mailadres van de eigenaar in kleine letters (`fit/routes.mjs:21`, `verbouwing/routes.mjs:39`, `groei/routes.mjs:63`).
