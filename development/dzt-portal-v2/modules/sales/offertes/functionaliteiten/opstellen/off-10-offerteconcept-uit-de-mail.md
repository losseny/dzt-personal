# OFF-10 Offerteconcept uit de mail

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** herkent DZT Mail een klantmail als offerteaanvraag, dan maakt een achtergrondtaak er een concept-offerte van: het model koppelt
  de vraag aan producten uit de catalogus, de code keurt dat en rekent het werk; wat nog moet worden uitgezocht komt bij Nog uitzoeken.
  Er gaat niets naar de klant of naar leveranciers.
- **Stand in v1:** schaduw. De ronde doet alleen iets als het beleid `offerteconcept` in `mail_actie_beleid` op `aan` staat
  (`offerte-uit-mail.mjs:88`); de beginstand is `schaduw` (`migraties/983-notion-producten.sql:21`). De stand in productie is `[onbekend]`.
- **Wie:** de taak werkt als de eigenaar (`server.mjs:1950`, `offerte-uit-mail.mjs:84`).
- **Schermen:** geen eigen scherm; het concept en zijn `open_punten` staan op het detail (OFF-02, `sales/schermen.js:971`).
- **Routes, functie of taak:** taak `offerte-uit-mail`, soort AI, elke `2 * 60e3` ms (`server.mjs:1949`, `achtergrond.mjs:39`); functie
  `offerteUitMailRonde` (`offerte-uit-mail.mjs:87-139`); het concept via `POST /api/offerteconcept` in dezelfde transactie
  (`offerte-uit-mail.mjs:120-123`).
- **Regels:**
  - per ronde hooguit één geplande mailactie `offerteconcept` van de laatste zeven dagen (`offerte-uit-mail.mjs:89-91`);
  - een gesprek dat niet zakelijk gewogen is (`prive` niet `false`) faalt met code `prive` (`offerte-uit-mail.mjs:95`);
  - alleen inkomende berichten van buiten het eigen domein (`offerte-uit-mail.mjs:96-99`);
  - één concept per gesprek: staat er al een dossier met regels of na concept, dan `stond_er_al` (`offerte-uit-mail.mjs:100-102`);
  - de klant komt uit het dossier, uit de prijsaanvraag of uit een zeker maildomein; anders faalt de actie met `klant`
    (`offerte-uit-mail.mjs:103-104`);
  - het model krijgt de catalogus zonder prijzen en zonder diensten, de lessen (OFF-11) en hooguit 12.000 tekens mail
    (`offerte-uit-mail.mjs:28-52`, `offerte-uit-mail.mjs:106-112`);
  - de keuring houdt alleen bestaande codes met een prijs, geen diensten, aantallen van 1 tot 1000, hooguit twaalf regels; een product dat de
    klant niet zelf noemde of een aantal dat niet in de mail staat wordt een open punt (`offerte-uit-mail.mjs:58-78`, `offerte-uit-mail.mjs:81`);
  - het werk rekent altijd de code (`offerte-uit-mail.mjs:73-75`);
  - een modelfout sluit de actie af met code `model` (`offerte-uit-mail.mjs:111-113`);
  - zonder regels wordt het een leeg concept met alleen titel en scope (`offerte-uit-mail.mjs:125-128`);
  - `aanvraag_thread` en `streef_op` worden gezet (`offerte-uit-mail.mjs:129-130`).
- **Gegevens:** leest `mail_actie_beleid`, `mail_actie`, `mail_threads`, `mailboxes`, `mail_weging`, `mail_messages`, `offerte`, `product`,
  `product_prijs`, `offerte_les`; schrijft `offerte`, `mail_actie`.
- **Toets:** `toets-offerte-uit-mail.mjs` (blokken "het voorstel keuren" regel 41 en "tegen de database" regel 104).
- **Zekerheid:** `[gecontroleerd]` voor de code; de stand van het beleid in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerteUitMailRonde`, `voorstelPrompt`, `keurVoorstel` | `offerte-uit-mail.mjs:87`, `offerte-uit-mail.mjs:28`, `offerte-uit-mail.mjs:58` |
| `elke('offerte-uit-mail', …)` | `server.mjs:1949` |
| `herkenAanvraag` (andere module) | `kantoor/prijsaanvraag.mjs`, genoemd in `offerte-uit-mail.mjs:6` |
