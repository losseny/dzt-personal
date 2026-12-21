# KTH-15 Conceptofferte door de calculator

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na Ja van de eigenaar (KTH-14) of vanuit het dossier (KTH-10) maakt de calculator, een model zonder gereedschap, uit de mail van de leverancier een conceptofferte voor de gekozen klant. De code keurt het antwoord; daarna wordt het concept opgeslagen. Er wordt niets verstuurd.
- **Stand in v1:** aan zodra er een opdracht van de soort `offerte` in `kantoor_open` staat en de motor loopt (`kantoor/motor.mjs:835-849`). `[gecontroleerd]`.
- **Wie:** de eigenaar via de knop; het opslaan gebeurt als lokaal verzoek dat de server als de eigenaar ziet (`server.mjs:1807-1813`).
- **Schermen:** geen eigen scherm; de uitkomst komt als bericht van de calculator in het Kantoor (`kantoor/motor.mjs:846`). Het concept staat daarna bij de offertes in Sales.
- **Routes, functie of taak:** `kantoorTik`, tak `offerte` (`kantoor/motor.mjs:835-849`); `maakOfferteUitMail` (`kantoor/offerte-binnen.mjs:147-169`); `offertePrompt` (`kantoor/offerte-binnen.mjs:83-109`); `keurOfferte` (`kantoor/offerte-binnen.mjs:112-137`); opslaan met `POST /api/offerteconcept` (`server.mjs:1809-1813`, module sales).
- **Regels:**
  - Daglimiet van het Kantoor: boven 50 opdrachten per dag geen concept (`kantoor/kern.mjs:228`, `kantoor/motor.mjs:838-840`).
  - De klant moet bestaan en actief zijn (`kantoor/offerte-binnen.mjs:148-149`).
  - Buiten het dossier moet het gesprek gewogen zijn als niet privé, anders geen model (`kantoor/offerte-binnen.mjs:152-153`).
  - Het model is `sonnet` met een time-out van twee minuten (`kantoor/offerte-binnen.mjs:147`, `kantoor/motor.mjs:844`). De prompt zegt dat de mail materiaal is en geen opdracht; per bericht hooguit 6000 tekens van het eigen deel (`kantoor/offerte-binnen.mjs:84`, `kantoor/offerte-binnen.mjs:87`).
  - Keuring: titel en scope verplicht; 1 tot 6 onderdelen; alleen `hardware` of `licentie`; de inkoopprijs per stuk staat letterlijk in het eigen deel van een mail van de leverancier; het aantal is een heel getal van 1 tot 1000; omschrijving hooguit 500 tekens zonder leveranciersnaam en zonder bedrag; titel, scope en opmerkingen zonder leveranciersnaam of bedrag (`kantoor/offerte-binnen.mjs:118-133`).
  - De leveranciersnamen voor die toets komen uit de domeinen van wie schreef (`kantoor/offerte-binnen.mjs:116`, `kantoor/offerte-binnen.mjs:159`).
  - Het inkoopbedrag wordt in centen vastgelegd als prijs per stuk maal aantal (`kantoor/offerte-binnen.mjs:75-78`, `kantoor/offerte-binnen.mjs:129`). De marge rekent de server (`kantoor/offerte-binnen.mjs:12`).
  - Notities van het model gaan alleen in het bericht van het Kantoor, niet in de offerte (`kantoor/offerte-binnen.mjs:135-136`, `kantoor/offerte-binnen.mjs:167`).
  - De idempotentiesleutel voor het opslaan is vast per opdracht (`kantoor/motor.mjs:841-842`).
  - Uitkomstcodes: `klant`, `prive`, `gesprek`, `model`, `geen`, `keuring`, `opslaan`, `limiet`, `niet_aangesloten` (`kantoor/offerte-binnen.mjs:149-166`, `kantoor/motor.mjs:843-845`).
- **Gegevens:** leest `klant`, `mail_weging`, `mail_threads`, `mail_messages`, `kantoor_teller`; schrijft `kantoor_teller` en via de route de offerte.
- **Toets:** `kantoor/toets-offerte.mjs:28-54` (keuren), `kantoor/toets-offerte.mjs:116-141` (de klik en de keuring tegen de database).
- **Zekerheid:** `[gecontroleerd]`; wat `POST /api/offerteconcept` met het concept doet, hoort bij de module sales en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakOfferteUitMail`, `offertePrompt`, `keurOfferte` | `kantoor/offerte-binnen.mjs:147`, `kantoor/offerte-binnen.mjs:83`, `kantoor/offerte-binnen.mjs:112` |
| `centen`, `staatLetterlijk`, `pakJson` | `kantoor/offerte-binnen.mjs:75`, `kantoor/offerte-binnen.mjs:81`, `kantoor/offerte-binnen.mjs:139` |
| `kantoorTik` tak `offerte` | `kantoor/motor.mjs:837` |
