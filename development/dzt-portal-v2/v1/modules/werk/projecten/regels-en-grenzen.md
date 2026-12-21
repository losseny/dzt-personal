# Projecten: regels en harde grenzen

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Het systeem zet nooit zelf een fase af en rondt nooit af.** Fase af, slepen en afronden zijn een klik (`werk/projecten.mjs:3-4`, `werk/projecten.mjs:591`). Uitzonderingen in code: de regel uit de agenda schrijft `uitvoerdatum` en `uitvoerder_id` (PRJ-39) en een overdracht schrijft `leider_id` (PRJ-54).
- **Niet zichtbaar = 404.** Zonder vlag `werk`, zonder recht of als agent geven de routes 404 "onbekend", hetzelfde als een route die niet bestaat (`werk/projecten.mjs:175`, `werk/projectlog.mjs:21`, `werk/projectnotitie.mjs:124`, `werk/projectauto.mjs:363`).
- **Gelijktijdig wijzigen.** Project, fase, taak en overdracht vragen `row_version`; een verschil geeft 409 (`werk/projecten.mjs:259-271`, `werk/projecten.mjs:843`, `werk/overleg.mjs:247`). Nummers in een fase onder één advisory lock per project (`werk/projecttaken.mjs:24-27`); Vul aan met AI per project na elkaar (`werk/projecten.mjs:1045`); de Notion-uitwisseling nooit dubbel (`werk/projecttaken.mjs:335`); meetings een slot per project en dag (`werk/projectnotitie.mjs:102`); projectlog een slot per bron en `extern_id` (`werk/projectlog.mjs:52`).
- **Afgerond is dicht.** Op een afgerond project weigeren de schrijfroutes met 409 (bijvoorbeeld `werk/projecten.mjs:499`, `werk/projecten.mjs:595`, `werk/projecten.mjs:820`, `werk/projecten.mjs:844`, `werk/projecten.mjs:1050`, `werk/projectauto.mjs:389`).
- **Verwijderen doet alleen de eigenaar.** Een fase en een taak weghalen (`werk/projecten.mjs:636`, `werk/projecten.mjs:936`); samenvoegen (`werk/projecten.mjs:573`); een logregel van de mailregel ongedaan maken (`werk/projectlog.mjs:67`). Opmerkingen, het projectlog (behalve het vinkje en `weg`) en de regels van een overdracht worden nooit gewijzigd (`werk/projecten.mjs:978`, `werk/projectlog.mjs:4`, `migraties/1241-projectlog-rapport.sql:8-11`).
- **Wat bij de partner niet komt.** Geen uren, geld, offertes, log, mail, bestanden, rapporten, afspraken, voorstellen, standregel, Notion-link of Drive-map (`werk/projecten.mjs:320`, `werk/projecten.mjs:350`, `werk/projecten.mjs:357`, `werk/projecten.mjs:402`, `werk/projecten.mjs:415-437`, `werk/projecten.mjs:449-450`, `werk/projecten.mjs:973`); alleen de routes in `PARTNER_ROUTES` (`server.mjs:341-344`).
- **Privacy richting de klant.** Op het klantscherm en in het overzicht voor de klant alleen `bespreek_tekst`, nooit de interne titel of wie van DZT (`werk/projecten.mjs:849`, `werk/scherm.js:201-203`). Een foto bij een opmerking blijft intern (`werk/projecten.mjs:1002`). Een escalatiepush heeft een vaste tekst zonder klant of taak (`werk/projecten.mjs:169-170`). Naar het model voor Vul aan met AI gaan namen van klant en eindklant gemaskeerd en nooit prijzen (`werk/projecten.mjs:1052`, `werk/projecten.mjs:1069-1077`). Naar het model voor een notitie gaan geen logins of wachtwoorden (`werk/projectnotitie.mjs:2-3`, `werk/projectnotitie.mjs:76`). In log en audit van de agenda-regel alleen ids en codes (`werk/projectauto.mjs:10`).
- **Mail en privé.** Mail bij een project alleen voor de eigenaar en nooit een gesprek dat als privé gewogen is (`werk/projecten.mjs:405-413`). Afspraken alleen uit een notitie die niet privé is (`werk/projecten.mjs:423-429`). Een privé-meeting wordt nooit aangevuld met tekst van een ander (`werk/projectnotitie.mjs:104`).
- **Grenzen per dag.** Vul aan met AI 3 keer per project per dag (`werk/aanvulling.mjs:15`); 10 templates per 24 uur voor het hele team (`werk/projecten.mjs:692`); 50 notities en meetingstukken per persoon per dag (`werk/projectnotitie.mjs:94`, `werk/projectnotitie.mjs:142`); één escalatiepush per taak per dag (`werk/projecten.mjs:1028`).
- **Idempotentie.** Een partner koppelen (`werk/projecten.mjs:460`), een PDF per sha256 (`werk/projecten.mjs:542-543`), een logregel per bron en `extern_id` (`werk/projectlog.mjs:51-55`), een open updatevraag per stuk werk (`werk/overleg.mjs:167-174`), een overdrachtregel per stuk werk (`werk/overleg.mjs:99-102`), een zet of vraag uit de agenda per sleutel (`werk/projectauto.mjs:302-305`, `werk/projectauto.mjs:317-318`), een inboxmelding per vaste sleutel (`werk/projecten.mjs:222`, `werk/overleg.mjs:124`).

## Audit-acties die deze module schrijft

| Actie | Vindplaats |
|---|---|
| `project.aangemaakt`, `klant.aangemaakt` | `werk/projecten.mjs:491`, `werk/projecten.mjs:485` |
| `project.werk_gewijzigd`, `project.afgerond`, `project.heropend` | `werk/projecten.mjs:527`, `werk/projecten.mjs:587` |
| `project.partner_erbij`, `project.partner_weg` | `werk/projecten.mjs:462` |
| `project.samengevoegd` | `werk/projecten.mjs:576` |
| `project.bij_akkoord`, `project.soort`, `project.vantemplate`, `project.template` | `werk/projecten.mjs:151`, `werk/projecten.mjs:740`, `werk/projecten.mjs:728`, `werk/projecten.mjs:700` |
| `project.kolom`, `project.fasestand` | `werk/projecten.mjs:766`, `werk/projecten.mjs:784` |
| `project.aanvulling` | `werk/projecten.mjs:1084`, `werk/projecten.mjs:1091` |
| `projectfase.toegevoegd`, `projectfase.gewijzigd`, `projectfase.weg`, `projectfase.af`, `projectfase.terug` | `werk/projecten.mjs:612`, `werk/projecten.mjs:629`, `werk/projecten.mjs:645`, `werk/projecten.mjs:663` |
| `projectstap.nieuw`, `projectstap.gewijzigd`, `projectstap.af`, `projectstap.terug`, `projectstap.weg`, `projectstap.wacht_vrij`, `projectstap.opmerking`, `projectstap.escaleer` | `werk/projecten.mjs:830`, `werk/projecten.mjs:928`, `werk/projecten.mjs:801`, `werk/projecten.mjs:944`, `werk/projecten.mjs:223`, `werk/projecten.mjs:1009`, `werk/projecten.mjs:1034`; `projectstap.weg` ook uit Notion (`werk/projecttaken.mjs:283`) |
| `projectvoorstel.ja`, `projectvoorstel.nee` | `werk/projecten.mjs:1114` |
| `document.opgeslagen`, `document.zicht`, `document.verwijderd` | `werk/projecten.mjs:546`, `werk/projecten.mjs:556`, `werk/projecten.mjs:564` |
| `projecttaak.import` | `werk/projecttaken.mjs:99` |
| `project.auto_gezet`, `project.auto_vraag`, `project.auto_ongedaan`, `project.auto_kies`, `project.auto_nee` | `werk/projectauto.mjs:307`, `werk/projectauto.mjs:321`, `werk/projectauto.mjs:414` |
| `projectlog.nieuw`, `projectlog.ongedaan`, `projectlog.rapport` | `werk/projectlog.mjs:61`, `werk/projectlog.mjs:70`, `werk/projectlog.mjs:79` |
| `projectnotitie.nieuw`, `projectnotitie.verwerkt`, `projectnotitie.bewerkt`, `projectmeeting.notities`, `projectmeeting.afspraak` | `werk/projectnotitie.mjs:144`, `werk/projectnotitie.mjs:155`, `werk/projectnotitie.mjs:230`, `werk/projectnotitie.mjs:195`, `werk/projectnotitie.mjs:212` |
| `werk.updatevraag`, `werk.updateantwoord`, `werk.overgedragen`, `werkoverdracht.nieuw`, `werkoverdracht.gewijzigd`, `werkoverdracht.keuze` | `werk/overleg.mjs:176`, `werk/overleg.mjs:217`, `werk/overleg.mjs:117`, `werk/overleg.mjs:240`, `werk/overleg.mjs:256`, `werk/overleg.mjs:270` |
