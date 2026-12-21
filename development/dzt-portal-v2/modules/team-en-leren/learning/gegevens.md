# Learning: gegevens

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Learning heeft een eigen schema `learning` met RLS op twee instellingen die de server per transactie zet: `learning.ik` (gebruiker-id) en `learning.eigenaar` (`'ja'` alleen voor de eigenaar) (`migraties/961-learning.sql:5-11`, `migraties/961-learning.sql:24-25`). RLS staat aan maar niet geforceerd: de runtime-rol `dzt_uren` valt eronder, de eigenaar van de tabellen (back-up, `npm run learning`) niet (`migraties/961-learning.sql:11-12`). De kennisbank staat in het schema `public`, zonder RLS.

## Tabellen van het leerdeel

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `learning.profiel` | Per persoon route (`basis`, `it`, `dev`, `lead`), begeleider, start, `keurder`, `stage`, `per_week` | `migraties/961-learning.sql:28`; `migraties/984-learning-lead.sql:4-5`, `migraties/991-stagiair-uren.sql:12`, `migraties/994-stage-vlag.sql:4`, `migraties/1002-learning-basis.sql:4-5`, `migraties/1085-learning-per-week.sql:4` | gezet door `scripts/learning.mjs` en `learning/routes.mjs` (`keurder`); gelezen door `learning/routes.mjs`, `learning/stof.mjs`, `learning/push.mjs`, `server.mjs:678`, `team/jedag.mjs`, `kantoor/vraag.mjs` |
| `learning.stuk` | Een stuk of opdracht per persoon per dag: onderdeel, vorm, titel, kernles, tekst, bronnen (ook video's), reflectie, toepassing, herhaal, opdracht, leestijd, `gelezen_op`, `vragen` | `migraties/961-learning.sql:43`; `migraties/1001-learning-vragen.sql:6`, `migraties/984-learning-lead.sql:6-7`, `migraties/1003-learning-basis-stuk.sql:2-3` | geschreven door `learning/stof.mjs` (batch, video's, vragen, volgorde) en `learning/routes.mjs` (`gelezen_op`); gelezen door `learning/routes.mjs`, `learning/dagplan.mjs`, `hr/cijfers.mjs`, de view `seizoen_punt` |
| `learning.antwoord` | Het reflectie-antwoord per stuk; alleen de persoon zelf | `migraties/961-learning.sql:66` | `learning/routes.mjs` |
| `learning.herhaal` | Uitkomst van de herhaling (ronde 3 of 14, `wist` of `terug`) | `migraties/961-learning.sql:74` | `learning/routes.mjs` |
| `learning.inlevering` | Inlevering bij een opdracht: tekst, link, foto (bytea), status, opmerking, checklist, beoordeling | `migraties/961-learning.sql:85` | `learning/routes.mjs`; gelezen door `hr/cijfers.mjs`, `seizoen_punt`; trigger `inlevering_inbox` (`migraties/1105-inbox-breed.sql:46`) |
| `learning.vraag` | Vraag erover en het antwoord van het model; alleen de persoon zelf | `migraties/961-learning.sql:107` | `learning/routes.mjs` |
| `learning.week0` | Per onderdeel van Week 0 gelezen, `check_goed`, `akkoord_op` | `migraties/961-learning.sql:121` | `learning/routes.mjs`, `learning/dagplan.mjs` |
| `learning.onboarding` | Status per punt van de onboarding-checklist | `migraties/961-learning.sql:132` | `learning/routes.mjs` |
| `learning.extra` | Losse opdracht per deelnemer: `keurders`, antwoorden, status, opmerkingen, `controle`, `titel` | `migraties/993-learning-extra.sql:7`; `migraties/999-learning-extra-controle.sql:5`, `migraties/1105-inbox-breed.sql:31` | `learning/routes.mjs`, `learning/dagplan.mjs`; gelezen door `hr/cijfers.mjs`, `seizoen_punt`; trigger `extra_inbox` (`migraties/1105-inbox-breed.sql:61`) |
| `learning.dagtaak` | Wat er met een taak van het dagplan gebeurde: afgevinkt met minuten, weggehaald, toegevoegd door de begeleider | `migraties/995-dagplan.sql:6` | `learning/routes.mjs`, `learning/dagplan.mjs`; ook `team/jedag.mjs:67`, `team/jedag.mjs:260-264`; gelezen door `uren.mjs` via `learning.dagplan_af` |
| `learning.push_dag` | Per persoon per dag de stand van de herinnering | `migraties/997-learning-push.sql:7` | `learning/push.mjs` |
| `learning.stukvragen` | Antwoorden op de vijf vragen per stuk, `ingestuurd_op`, `controle` | `migraties/1001-learning-vragen.sql:11` | `learning/routes.mjs` |
| `learning.stage` | Per stagepunt `klaar`, `afgevinkt_op`, `tekst` | `migraties/1043-learning-stage.sql:6`; `migraties/1052-learning-stage-tekst.sql:4-6` | `learning/routes.mjs` |
| `learning.nieuws` | Nieuwsregels; Learning schrijft er "Nieuw: ..." of "Bijgewerkt: ..." bij een artikel | `migraties/1015-nieuws-doel.sql:8` | geschreven door `learning/kennis.mjs:393`, `learning/kennis-aanpassen.mjs:203`; verder `team/jedag.mjs` (module Profiel en team) |
| `learning.nieuws_gelezen`, `learning.doel` | Gelezen nieuws en het doel van de week | `migraties/1015-nieuws-doel.sql:20`, `migraties/1015-nieuws-doel.sql:30` | niet door de bestanden van Learning; door `team/jedag.mjs` (module Profiel en team) |

## Functies in het schema

| Functie | Wat | Migratie |
|---|---|---|
| `learning.ik()`, `learning.eigenaar()`, `learning.begeleidt(g)`, `learning.zicht(g)` | De basis van de RLS | `migraties/961-learning.sql:24-40` |
| `learning.urenkeurder(g)` | Voor Uren: het id van de begeleider als die de uren keurt, anders NULL (`SECURITY DEFINER`) | `migraties/991-stagiair-uren.sql:16` |
| `learning.op_stage(g)` | Op stage: profiel op `it`, `dev` of `basis` met `stage` (`SECURITY DEFINER`) | `migraties/992-stage-keurder.sql:3`, `migraties/994-stage-vlag.sql:5`, `migraties/1312-stage-route-basis.sql:4` |
| `learning.dagplan_af(g, van, tot)` | Voor Uren: de afgevinkte taken in een periode (`SECURITY DEFINER`) | `migraties/995-dagplan.sql:36` |
| `learning.open_tot(g, d)` | Tot welke dag de stukken open staan | `migraties/1085-learning-per-week.sql:7` |
| `learning.inlevering_inbox()`, `learning.extra_inbox()`, `learning.nieuws_inbox()` | Triggers naar de inbox | `migraties/1105-inbox-breed.sql:34`, `migraties/1105-inbox-breed.sql:50`, `migraties/1105-inbox-breed.sql:65` |

## Tabellen van de kennisbank

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `kennis_item` | Een artikel: id (`notion_id`, 32 hex), titel, component, soort, status, symptoom, oplossing, versie, `kb_link`, inhoud, `bewerkt`, `door`, `regel_aan` | `migraties/1008-kennisbank.sql:6`; `migraties/1209-kennis-in-postgres.sql:7`, `migraties/1344-vraagdzt.sql:30` | `learning/kennis.mjs`, `learning/kennis-aanpassen.mjs`; ook `werk/projecten.mjs`, `kantoor/vraag.mjs`, `klus/templates.mjs`, `vraagdzt/vraag.mjs`, `zoek/zoek.mjs`, `urenmcp/mcp.mjs` |
| `kennis_versie` | De vorige stand bij elke wijziging; alleen toevoegen | `migraties/1209-kennis-in-postgres.sql:10` | `learning/kennis.mjs` |
| `kennis_beeld` | Plaatjes (bytea) per artikel | `migraties/1011-kennis-beeld.sql:6` | `learning/kennis.mjs`, `learning/kennis-aanpassen.mjs` |
| `kennis_vraag` | Vragen aan de kennisbank met antwoord, code en ids; later `duim` | `migraties/1009-kennisbank-vraag.sql:4`; `migraties/1344-vraagdzt.sql:32` | `learning/kennis.mjs`; ook `vraagdzt/vraag.mjs` |
| `kennis_bijlage` | Scripts en bestanden (bytea) met sha256, versie, `vervangt`, `vervallen` | `migraties/1415-kennis-bijlagen.sql:6` | `learning/kennis.mjs` |

## Gedeelde tabellen die Learning gebruikt

| Tabel | Gebruik | Vindplaats |
|---|---|---|
| `gebruiker` | Naam, e-mail, rol, `actief` | `learning/routes.mjs:188-189`, `learning/dagplan.mjs:55`, `learning/push.mjs:34-37` |
| `klant` | Namen als verboden woorden in lesstof, antwoorden en artikelen | `learning/routes.mjs:363`, `learning/stof.mjs:380`, `hulp.mjs:26-30` |
| `push_toestel` (kolom `learning`), `app_users` | Toestellen voor de herinnering | `migraties/997-learning-push.sql:5`, `learning/routes.mjs:375-396`, `learning/push.mjs:34-57` |
| `audit_event` | Audit en daglimieten van de kennisbank | `learning/kennis.mjs:388`, `learning/kennis.mjs:489`, `learning/kennis-aanpassen.mjs:153` |
| `instelling` | `learning_weekbatch` | `learning/stof.mjs:552` |
| `feature_flag` | De flags van [flags en instellingen](flags-en-instellingen.md) | `migraties/961-learning.sql:188`, `migraties/997-learning-push.sql:15`, `migraties/1008-kennisbank.sql:21`, `migraties/1415-kennis-bijlagen.sql:21` |
| `rol_permissie` | `learning.leren` voor de rol stagiair | `migraties/961-learning.sql:22` |
| `inbox` | Via de triggers en `inbox_meld` | `migraties/1105-inbox-breed.sql:27-70` |

## Eenheden en vaste afspraken

- Datums als `JJJJ-MM-DD` in de tijdzone Europe/Amsterdam (`leren/motor.mjs:10`); werkdag is maandag tot en met vrijdag, zonder feestdagen (`leren/motor.mjs:13`, `learning/dagplan.mjs:44`).
- Tijden in hele minuten (`learning.dagtaak.min`, `af_min`, 5 tot 600; `migraties/995-dagplan.sql:13-16`); leestijd in minuten, 1 tot 60 (`migraties/961-learning.sql:57`, `learning/stof.mjs:206`).
- Foto's en bestanden als bytea in de database, met grenzen in de CHECK's (`migraties/961-learning.sql:92`, `migraties/1011-kennis-beeld.sql:10`, `migraties/1415-kennis-bijlagen.sql:10`).
- De AI-controle als jsonb: `{"bezig": true}`, `{"ok": true, "per": [...]}`, `{"ok": false, "code": ...}` (`migraties/999-learning-extra-controle.sql:3`, `migraties/1001-learning-vragen.sql:9-10`).
- Routes, Week 0, onboarding, losse opdrachten en de stage staan in de code, niet in de database (`learning/route.mjs`, `learning/welkom.mjs`, `learning/extra.mjs`, `learning/stage.mjs`).
