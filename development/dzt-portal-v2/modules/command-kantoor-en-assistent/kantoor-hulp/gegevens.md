# Kantoor-hulp: gegevens

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen en kolommen

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `offerte_inkoop` | Per dossier per leverancier één inkoopvraag: leverancier (id of domein), adres, concept in DZT Mail, Gmail-thread, stand (`concept`, `wacht`, `prijs`, `antwoord`), verstuurd, opvolgen, laatste antwoord, opvolgconcept met code, bellen | `migraties/510-offertedossier.sql:11-27` | schrijven: `kantoor/dossier.mjs:60`, `kantoor/dossier.mjs:75`, `kantoor/dossier.mjs:87`, `kantoor/dossier.mjs:100`, `kantoor/dossier.mjs:174`, `kantoor/dossier.mjs:246`, `kantoor/prijsaanvraag.mjs:248`; lezen: `kantoor/dossier.mjs:189`, `kantoor/prijsaanvraag.mjs:236`; ook `kantoor/routes.mjs:140` (module kantoor-motor) |
| `offerte` (kolommen van het dossier) | `aanvraag_thread` (de mail van de klant, uniek), `streef_op`, `streef_push_op`, `calculator_op`, `calculator_code` | `migraties/510-offertedossier.sql:4-10` | `kantoor/dossier.mjs:106-107`, `kantoor/dossier.mjs:121`, `kantoor/dossier.mjs:183-188`, `kantoor/dossier.mjs:223-236`, `kantoor/prijsaanvraag.mjs:183-186`; ook `kantoor/motor.mjs:571`, `kantoor/routes.mjs:141` |
| `feedback` | Een melding (verwacht, gebeurd, scherm, screenshot met type) of een check-in van de week (cijfer, goed, minder, gesprek); de indeling van het model (`ai_*`); de stand | `migraties/1062-feedback.sql:6-32` | `kantoor/feedback.mjs`, `kantoor/feedback-claude.mjs`; ook `releases/`, `urenapp/routes.mjs:270` (zie [koppelingen](koppelingen.md)) |
| `feedback` (latere kolommen) | `claude_oordeel`, `claude_notitie`, `claude_commit`, `claude_op` | `migraties/1088-feedback-claude.sql:4-7` | `kantoor/feedback-claude.mjs:75` |
| | `antwoord`, `antwoord_op`; oordeel `vraag` erbij | `migraties/1132-feedback-vraag.sql:4-6` | `kantoor/feedback.mjs:295` |
| | `besluit`, `besluit_op` | `migraties/1162-feedback-besluit.sql:5` | `kantoor/feedback.mjs:275-278` |
| | `uitvoer_op` | `migraties/1199-releases.sql:25` | `kantoor/feedback.mjs:276-278`, `kantoor/feedback-claude.mjs:105` |
| | `werk`, `werk_reden`, `learning`, `tools`, `verbeter_id` | `migraties/1223-checkin.sql:8-13` | `kantoor/feedback.mjs:211-226` |
| `dashboard_keuze` | Per persoon per rol (`it`, `dev`) de gekozen borden (1 tot 15) en een opmerking | `migraties/1326-dashboardkeuze.sql:5-12` | `kantoor/dashboardkeuze.mjs:42-62` |

Rijbeveiliging: `feedback` en `dashboard_keuze` hebben policies op `learning.ik()` en `learning.eigenaar()` (`migraties/1062-feedback.sql:36-41`, `migraties/1326-dashboardkeuze.sql:13-17`). De routes zetten die context met `inLearning` (`learning/stof.mjs:334-340`). Bij `dashboard_keuze` mag de eigenaar alles lezen maar alleen zijn eigen rijen schrijven.

## Tabellen van andere modules die deze module gebruikt

Gemaakt in: zie [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md).

| Tabel | Gebruik | Vindplaats |
|---|---|---|
| `offerte` | lezen en schrijven (status, nummer, regels, review, klant); nieuw dossier via `nieuweOfferte` (module sales) | `kantoor/dossier.mjs:183-188`, `kantoor/prijsaanvraag.mjs:185` |
| `offerte_mail` | lezen: domein van een eerdere offertemail | `kantoor/prijsaanvraag.mjs:174` |
| `klant` | lezen: naam, actief | `kantoor/dossier.mjs:185`, `kantoor/offerte-binnen.mjs:148` |
| `mail_messages`, `mail_threads`, `mailboxes`, `mail_drafts`, `mail_weging` | lezen; `mail_drafts.voorstel` schrijven | `kantoor/dossier.mjs:53-73`, `kantoor/dossier.mjs:150-153`, `kantoor/dossier.mjs:168`, `kantoor/offerte-binnen.mjs:51-58`, `kantoor/prijsaanvraag.mjs:140-145`, `kantoor/prijsaanvraag.mjs:226-235` |
| `mailbox_grants`, `app_users` | lezen: postvak van de gebruiker bij handmatig koppelen | `kantoor/dossier.mjs:211-213` |
| `mail_actie`, `mail_actie_beleid` | lezen; `mail_actie` schrijven (stand, code, doel) | `kantoor/dossier.mjs:37`, `kantoor/prijsaanvraag.mjs:144-145`, `kantoor/prijsaanvraag.mjs:194-197` |
| `kantoor_open`, `kantoor_gemeld`, `kantoor_bericht`, `kantoor_teller`, `kantoor_recht` | opdrachten en meldingen van het Kantoor (module kantoor-motor) | `kantoor/dossier.mjs:125`, `kantoor/motor.mjs:1124`, `kantoor/motor.mjs:1134-1136`, `kantoor/motor.mjs:1158`, `kantoor/motor.mjs:838-840` |
| `gebruiker` | lezen: naam, rol, e-mail, actief | `kantoor/feedback.mjs:123`, `kantoor/feedback.mjs:170`, `kantoor/feedback-claude.mjs:25` |
| `project`, `werkitem` | lezen: naam en sleutel voor de titel van het belletje | `kantoor/feedback.mjs:117-118` |
| `inbox` | schrijven via `inbox_meld` | `kantoor/feedback.mjs:127`, `kantoor/feedback-claude.mjs:64`, `migraties/1080-inbox.sql:25` |
| `release` | lezen: versie; schrijven via `nieuweRelease` | `kantoor/feedback.mjs:153`, `kantoor/feedback-claude.mjs:80-81` |
| `instelling` | sleutel `feedback.ronde` | `kantoor/feedback-claude.mjs:43-44`, `server.mjs:2228` |
| `feature_flag` | `kantoor.offerte`, `kantoor.push.offerte`, `cc.push.opvolging` | zie [flags-en-instellingen](flags-en-instellingen.md) |
| `seizoen_punt` (view) | vijf punten per check-in | `migraties/1223-checkin.sql:61` |

## Eenheden en vaste afspraken

- Datums van het dossier zijn `JJJJ-MM-DD` in Europe/Amsterdam (`kantoor/dossier.mjs:24-25`). Werkdagen zijn maandag tot en met vrijdag zonder feestdagen (`kantoor/dossier.mjs:26`).
- Inkoopbedragen van de calculator zijn centen als tekst: prijs per stuk maal aantal (`kantoor/offerte-binnen.mjs:75-78`, `kantoor/offerte-binnen.mjs:129`).
- De week van de check-in is de maandag in Europe/Amsterdam (`kantoor/feedback.mjs:26-30`).
- Het screenshot staat als `bytea` in de database, hooguit 3 MB (`migraties/1062-feedback.sql:15`).
- Idempotentie: `feedback.uuid` is uniek (`migraties/1062-feedback.sql:8`); sleutels in UUID-vorm uit sha256 voor DZT Mail (`kantoor/dossier.mjs:36`, `kantoor/prijsaanvraag.mjs:132`).
