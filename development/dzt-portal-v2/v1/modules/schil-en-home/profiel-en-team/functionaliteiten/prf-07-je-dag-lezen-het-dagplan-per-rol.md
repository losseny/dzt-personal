# PRF-07 Je dag lezen: het dagplan per rol

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een medewerker of techlead krijgt voor vandaag zijn zakelijke afspraken, zijn open tickets, wat op hem wacht en als techlead de tickets zonder eigenaar. De stagiair en de eigenaar krijgen hier geen plan.
- **Stand in v1:** de route is aan, zonder flag (`team/jedag.mjs:182-189`). Het scherm dat het plan toont staat in Command en is op het portaal doorgestuurd (zie PRF-14); Home op het portaal gebruikt van deze route alleen het nieuws (`portaal/portaal.js:260`, `portaal/portaal.js:463-464`). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker behalve de agent (`team/jedag.mjs:130`, `team/jedag.mjs:183`). De eigenaar krijgt geen plan en geen doel (`team/jedag.mjs:184-187`). Wie de rol `stagiair` heeft of een dagplan in Learning, krijgt `plan: null` (`team/jedag.mjs:117`, `team/jedag.mjs:126`). Op `app.dztechnologies.dev` mag de rol stagiair alleen `GET /api/jedag` (`server.mjs:327`).
- **Schermen:** Command, `#jedag` (`toonJeDag`, `app.js:1305-1458`). De functie `voor` wordt ook gebruikt door Vraag DZT (`kantoor/vraag.mjs:115`) en door de watchtower (PRF-13).
- **Routes, functie of taak:** `GET /api/jedag` (`team/jedag.mjs:182-189`); `voor` (`team/jedag.mjs:109-129`); `werkplan` (`team/jedag.mjs:65-75`); `zakelijkeAfspraken` (`team/jedag.mjs:39-50`); aangemaakt in `server.mjs:640-642`, gekoppeld in `server.mjs:1019`.
- **Regels:** Geen werkdag: geen plan (`team/jedag.mjs:66`). Agenda: de eigen agenda van maandag tot en met vrijdag van deze week (`team/jedag.mjs:103-105`), alleen als het adres van de agenda gelijk is aan dat van de persoon (`team/jedag.mjs:112`); niet gekoppeld geeft `agenda: null` en `agendaGekoppeld: false` (`team/jedag.mjs:72`, `team/jedag.mjs:127`). Zakelijk is een afspraak die voor 18:00 begint en uiterlijk 18:00 op dezelfde dag eindigt, niet privé of sport, geen reis of reisinformatie, met een call, genodigden of een plek (`team/jedag.mjs:41-47`). Tickets: de issues uit `linear()` (de server geeft `service()` mee, `server.mjs:640`) waarvan de eigenaar zijn e-mailadres heeft, nieuwste eerst (`team/jedag.mjs:58-59`, `team/jedag.mjs:69`). Per ticket: sleutel `linear:<nummer>:<vandaag>`, titel tot 200 tekens, 60 minuten, een link alleen als die met `https://` begint, de status (Triage met een eigenaar heet Te doen), de ouderdom in dagen en het label monitoring bij `bron` gelijk aan `storing` (`team/jedag.mjs:53-55`). Triage alleen voor de rol `techlead`: tickets zonder eigenaar, hooguit 15 (`team/jedag.mjs:70`, `team/jedag.mjs:126`); `null` als de issues niet te lezen zijn (`team/jedag.mjs:72`). Wacht op jou komt uit `wachtOpJou` (`team/jedag.mjs:111`, `team/jedag.mjs:73`). Is Service niet te lezen, dan staat er een melding in het plan (`team/jedag.mjs:74`). Of een taak af is komt uit `learning.dagtaak` van vandaag (`team/jedag.mjs:67-68`). De route staat in `ZONDER_BON` (`server.mjs:1116`) en in `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** leest `learning.dagtaak`, `klant`, `dossier_item`, `learning.nieuws`, `learning.nieuws_gelezen`, `learning.doel`; buiten de database de agenda van de persoon en de issues van Service.
- **Toets:** `learning/toets.mjs:1091`, `learning/toets.mjs:1118-1130`.
- **Zekerheid:** `[gecontroleerd]`; `wachtOpJou`, `heeftDagplan`, `agendaSuggesties` en `service()` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakJeDagRoutes`, `voor`, `bronnen` | `team/jedag.mjs:99`, `team/jedag.mjs:109`, `team/jedag.mjs:102` |
| `werkplan`, `ticket`, `zakelijkeAfspraken` | `team/jedag.mjs:65`, `team/jedag.mjs:53`, `team/jedag.mjs:39` |
| `toonJeDag` | `app.js:1305` |
| `jedag` in de server | `server.mjs:640` |
