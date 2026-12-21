# Kantoor-hulp: flags en instellingen

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags (`feature_flag`)

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `kantoor.offerte` | De melding offerte binnen (KTH-13, KTH-14) | `false` | `migraties/507-kantoor-offerte.sql:8`, `kantoor/motor.mjs:1122` |
| `kantoor.push.offerte` | De push bij die melding; de server geeft de motor `push: null`, dus de push gaat nooit. Migratie 511 noemt de flag vervangen door de bundels | `false` | `migraties/507-kantoor-offerte.sql:9`, `kantoor/motor.mjs:1128`, `server.mjs:1814-1816`, `migraties/511-bundels.sql:28-29` |
| `cc.push.opvolging` | De pushes van de dossierronde (opvolgen, bellen, streefdatum); idem: de push gaat nooit | `false` | `migraties/510-offertedossier.sql:35-36`, `kantoor/motor.mjs:1153`, `migraties/511-bundels.sql:28-29` |
| `kantoor.motor` | De hele lus van het Kantoor, waar de dossierronde en de meldingen in hangen (module kantoor-motor) | zie kantoor-motor | `kantoor/motor.mjs:1192` |

## Beleid van mailacties (`mail_actie_beleid`, uit, schaduw of aan)

| Sleutel | Wat het regelt | Beginwaarde | Vindplaats |
|---|---|---|---|
| `opvolgconcept` | Het opvolgvoorstel na twee werkdagen (KTH-06) | `schaduw` | `migraties/510-offertedossier.sql:32`, `kantoor/dossier.mjs:82` |
| `dossierofferte` | De calculator vult het dossier (KTH-10) | `schaduw` | `migraties/510-offertedossier.sql:32`, `kantoor/dossier.mjs:114` |
| `prijsaanvraag` | De melding offerteaanvraag (KTH-17) en het schrijven van prijsaanvragen (KTH-18) | `schaduw` | `migraties/123-mail-offerteaanvraag.sql:7`, `kantoor/prijsaanvraag.mjs:145`, `kantoor/prijsaanvraag.mjs:202` |

Zonder rij geldt `uit` (`kantoor/dossier.mjs:37`). Zetten gaat met `npm run mail -- acties <sleutel> schaduw|uit|aan` (`scripts/mail.mjs:100-117`, module mail).

## Recht van een medewerker van het Kantoor (`kantoor_recht`)

| Medewerker en actie | Wat het regelt | Vindplaats |
|---|---|---|
| `secretaris` / `prijsaanvraag` | Op `uit` geen melding offerteaanvraag | `kantoor/motor.mjs:1134-1135` |
| De knop bij `offerte` met een dossier en bij `opvolgconcept` | Altijd een knop, los van het recht | `kantoor/motor.mjs:451-453` |

## Instellingen (`instelling`)

| Sleutel | Wat erin staat | Vindplaats |
|---|---|---|
| `feedback.ronde` | `{ op, open, zet }` van de laatste run van de feedbackronde | `kantoor/feedback-claude.mjs:43-44`, `kantoor/feedback-claude.mjs:99`, `server.mjs:2228` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Opvolgen na | 2 werkdagen | `kantoor/dossier.mjs:33` |
| Bellen na | 4 werkdagen | `kantoor/dossier.mjs:33` |
| Streefdatum | 5 werkdagen na de eerste mail van de klant | `kantoor/dossier.mjs:33` |
| Calculator vult het dossier | als alle leveranciers antwoordden of vanaf 1 werkdag vóór de streefdatum | `kantoor/dossier.mjs:120` |
| Stille uren dossierronde | buiten 08:00-20:00 | `push.mjs:16` |
| Offerte binnen: terugkijken | 2 dagen | `kantoor/offerte-binnen.mjs:50` |
| Offerteaanvraag: terugkijken | 7 dagen | `kantoor/prijsaanvraag.mjs:144` |
| Conceptofferte | 1 tot 6 onderdelen, aantal 1 tot 1000, omschrijving 500 tekens, 5 opmerkingen, 6 notities | `kantoor/offerte-binnen.mjs:119`, `kantoor/offerte-binnen.mjs:126-127`, `kantoor/offerte-binnen.mjs:132`, `kantoor/offerte-binnen.mjs:136` |
| Prijsaanvraag | 1 tot 15 artikelen, aantal 1 tot 1000, 5 vragen van hooguit 300 tekens, mailtekst naar het model 12000 tekens | `kantoor/prijsaanvraag.mjs:97`, `kantoor/prijsaanvraag.mjs:107`, `kantoor/prijsaanvraag.mjs:114`, `kantoor/prijsaanvraag.mjs:210` |
| Model van de calculator | `sonnet`, 2 minuten | `kantoor/offerte-binnen.mjs:147`, `kantoor/prijsaanvraag.mjs:193` |
| Daglimiet van het Kantoor | 50 | `kantoor/kern.mjs:228` |
| Meldingen per gebruiker | 20 per 24 uur | `kantoor/feedback.mjs:22` |
| Tekstvelden van feedback | verwacht, gebeurd en de check-invelden 2000; scherm 200; verbeterpunt 300; besluit en antwoord 1 tot 2000 | `kantoor/feedback.mjs:207-208`, `kantoor/feedback.mjs:238`, `kantoor/feedback.mjs:267`, `kantoor/feedback.mjs:294` |
| Screenshot | 4.200.000 tekens base64, 3 MB, PNG of JPEG | `kantoor/feedback.mjs:242-245` |
| Indeling door het model | 120 seconden; samenvatting en actie 400 tekens | `kantoor/feedback.mjs:91`, `kantoor/feedback.mjs:68` |
| Check-in open | donderdag tot en met maandag 12:00 (Europe/Amsterdam) | `kantoor/feedback.mjs:41` |
| Overzicht eigenaar | 100 rijen; trend 56 dagen | `kantoor/feedback.mjs:166`, `kantoor/feedback.mjs:175` |
| Eigen meldingen | 10 | `kantoor/feedback.mjs:179` |
| Feedbackronde | `open` 20, `uitvoeren` 30; notitie 1000; commit 7-40 hex | `kantoor/feedback-claude.mjs:97`, `kantoor/feedback-claude.mjs:103`, `kantoor/feedback-claude.mjs:51-53` |
| Ronde zichtbaar | klaar na 30 minuten; niet gedraaid na 3 uur | `kantoor/feedback-claude.mjs:39-40` |
| Uitrol | health tot 40 keer om de 2 seconden | `kantoor/feedback-werk.mjs:52` |
| Dashboardkeuze | 15 borden; opmerking 500 | `kantoor/dashboardkeuze.mjs:13`, `kantoor/dashboardkeuze.mjs:57` |

## Wat op het toestel staat

Niets van deze module wordt op het toestel bewaard; Command houdt `/api/feedback` buiten de lokale kopie (`app.js:5093`). Zie [offline-en-toestellen](offline-en-toestellen.md).
