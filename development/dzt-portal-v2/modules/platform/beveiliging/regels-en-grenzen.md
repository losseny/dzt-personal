# Beveiliging: regels en harde grenzen

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module nooit doet

- Er gaat niets van de eigen gegevens naar de bronnen: alleen ophalen met de koppen `Accept` en `User-Agent` (`beveiliging/bronnen.mjs:3`, `beveiliging/bronnen.mjs:16`).
- Er gaat geen mail vanzelf naar een klant: het mailvoorstel blijft een concept in de mailbox van de eigenaar (`beveiliging/melding.mjs:146-152`); de dagmail gaat alleen naar het adres uit de configuratie (`beveiliging/melding.mjs:80`); de teammail alleen naar adressen uit de database (`beveiliging/melding.mjs:214-216`).
- Er wordt niets geïnstalleerd of gewijzigd bij een klant; de module schrijft alleen in de eigen database (`beveiliging/bot.mjs:8`).
- Naar het taalmodel gaan alleen de openbare titel en omschrijving van een melding, geen klant en geen apparaat (`beveiliging/bot.mjs:207`, `beveiliging/bot.mjs:212`).
- In de mail aan een klant, de teammail en de gegevens voor My DZT staat van een apparaat alleen de naam of het aantal (`beveiliging/melding.mjs:109`, `beveiliging/melding.mjs:191`, `beveiliging/melding.mjs:169`). In de tekst van het ticket gaat het IP-adres niet mee (`beveiliging/bot.mjs:173`).
- Een ronde zet de vlaggen niet zelf; dat kan alleen het script op de opdrachtregel (`beveiliging/bot.mjs:325-345`).

## Sloten en toegang

- De lijst en het wegzetten: de eigenaar altijd; het team alleen in de stand `aan` en alleen rijen met contract (`beveiliging/bot.mjs:251`, `beveiliging/bot.mjs:258`, `beveiliging/bot.mjs:260`).
- De offerte: alleen de eigenaar (`beveiliging/bot.mjs:273`).
- De software per apparaat: `werk.gebruiken` (`beveiliging/bot.mjs:303`, `beveiliging/bot.mjs:309`).
- Een agent heeft nergens toegang (`beveiliging/bot.mjs:246-247`).
- Geen toegang geeft 404 `onbekend` (`beveiliging/bot.mjs:251`).
- De eigenaar is hier: het recht `cc.eigenaar`, geen agent en het e-mailadres gelijk aan de waarde uit de configuratie (`beveiliging/bot.mjs:246`, `server.mjs:1065`).

## Standen

- De bot: `uit`, `schaduw`, `aan` (`beveiliging/bot.mjs:25-28`).
- Een treffer: `schaduw`, `nieuw`, `ticket`, `offerte`, `nee` (`migraties/1435-securitybot.sql:37`). De overgangen in de code: nieuw gemaakt als `schaduw` of `nieuw` (`beveiliging/bot.mjs:119`); `nieuw` naar `ticket` (`beveiliging/bot.mjs:183`); elke stand zonder offerte en zonder contract naar `offerte` (`beveiliging/bot.mjs:276-277`, `beveiliging/bot.mjs:289`); `schaduw` of `nieuw` naar `nee` (`beveiliging/bot.mjs:296-297`); `schaduw` naar `nieuw` alleen door het script met `aan` (`beveiliging/bot.mjs:336`).
- Het matchen raakt een treffer in de stand `ticket`, `offerte` of `nee` niet meer aan (`beveiliging/bot.mjs:110`, `beveiliging/bot.mjs:117`).

## Eén keer

- Per melding per klant één treffer (`migraties/1435-securitybot.sql:42`).
- Per update één ticket, via `bronRef` (`beveiliging/bot.mjs:181`, `werk/routes.mjs:95-98`).
- Per treffer één offerte (`beveiliging/bot.mjs:277`).
- Per melding per persoon één belletje, via de sleutel in de inbox (`beveiliging/melding.mjs:47`, `migraties/1080-inbox.sql:29`).
- Per dag één dagmail, via de rij die voor het versturen wordt geschreven (`beveiliging/melding.mjs:76-79`).
- Per melding één teammail, via de rij die voor het versturen wordt geschreven (`beveiliging/melding.mjs:231-233`).
- Per klant en hoogste treffer-id één mailconcept, via de sleutel van het concept (`beveiliging/melding.mjs:146`).
- De routes van deze module gebruiken geen `Idempotency-Key` in de eigen code; of de laag eromheen dat doet is niet gelezen `[onbekend]`.

## Audit

De audit-acties die de module schrijft:

| Actie | Wanneer | Wat erin staat | Vindplaats |
|---|---|---|---|
| `werkitem.nieuw` | Een nieuw ticket van de bot, zonder gebruiker | sleutel van het ticket, de bron, de id's van de treffers | `beveiliging/bot.mjs:182` |
| `beveiliging.offerte` | Een offerte-concept gemaakt | id van de offerte, de soort | `beveiliging/bot.mjs:290` |
| `beveiliging.nee` | Een treffer weggezet | niets | `beveiliging/bot.mjs:298` |
| `projectdoc.software` | Een versie gezet of weggehaald | product, oude en nieuwe versie | `beveiliging/bot.mjs:319` |

Het script op de opdrachtregel en de rondes voor belletje, dagmail, mailvoorstel en teammail schrijven geen audit.

## Log

- De ronde: status, foutcode en id's van tickets (`server.mjs:2196`).
- De dagmail: aantal en stand (`beveiliging/melding.mjs:83`).
- De teammail: id van de melding, stand, aantal ontvangers, aantal klanten (`beveiliging/melding.mjs:243`).
- Een fout van een bron geeft alleen een code zoals `bron_<status>` (`beveiliging/bronnen.mjs:17`, `beveiliging/bot.mjs:225`).

## Privacy

- De lijstroute geeft per apparaat ook het IP-adres terug (`beveiliging/bot.mjs:141`, `beveiliging/bot.mjs:146`); het scherm toont alleen de naam (`werk/scherm.js:1424`).
- De omschrijving van een ticket bevat klantnamen en namen van apparaten (`beveiliging/bot.mjs:199`).
- De belletjes en de dagmail bevatten klantnamen (`beveiliging/melding.mjs:36-37`, `beveiliging/melding.mjs:61`).
