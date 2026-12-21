# KTH-10 De calculator vult het dossier

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zijn de prijzen binnen, dan laat het systeem de calculator (een model) de bestaande concept-offerte van het dossier vullen met de prijzen uit de antwoorden van de leveranciers. Het blijft een concept dat de eigenaar zelf afmaakt en verstuurt.
- **Stand in v1:** achter het beleid `dossierofferte` in `mail_actie_beleid`; beginwaarde `schaduw` (`migraties/510-offertedossier.sql:32`); zonder rij `uit` (`kantoor/dossier.mjs:37`). In de schaduw alleen `calculator_code = 'schaduw'` (`kantoor/dossier.mjs:121-123`). Deze stap hangt niet af van werkdag of tijd (`kantoor/dossier.mjs:113-128` staat buiten `if (binnen)`). De stand in productie is `[onbekend]`.
- **Wie:** geen gebruiker; met het beleid op `aan` zonder knop van de eigenaar (`kantoor/dossier.mjs:124-126`).
- **Schermen:** geen eigen scherm. De uitkomst komt als bericht van de calculator in het gesprek van de secretaris in het Kantoor (`kantoor/motor.mjs:846`); de lijst van KTH-11 toont "De calculator maakt het concept" (`kantoor/dossier.mjs:199`).
- **Routes, functie of taak:** `dossierRonde`, stap 6 (`kantoor/dossier.mjs:113-128`) zet een opdracht in `kantoor_open` (soort `offerte`, medewerker `calculator`); `kantoorTik` voert hem uit (`kantoor/motor.mjs:835-849`) met `maakOfferteUitMail` (`kantoor/offerte-binnen.mjs:147-169`); opslaan via `POST /api/offerteconcept` als lokaal verzoek (`server.mjs:1809-1813`, module sales).
- **Regels:**
  - Een offerte in concept, `calculator_op` leeg, nog zonder regels, met minstens één leverancier op `prijs` (`kantoor/dossier.mjs:115-119`).
  - Alle leveranciers antwoordden (prijs of antwoord), of vandaag is op of na één werkdag vóór de streefdatum (`kantoor/dossier.mjs:120`).
  - Eén keer: `calculator_op` wordt vastgelegd vóór de opdracht (`kantoor/dossier.mjs:121-122`).
  - De opdracht krijgt de Gmail-gesprekken met een prijs, de klant en het offerte-id (`kantoor/dossier.mjs:125-126`). Met meer dan één gesprek vraagt de prompt per regel de goedkoopste leverancier te kiezen en de vergelijking in de interne notities te zetten (`kantoor/offerte-binnen.mjs:99-100`, `kantoor/offerte-binnen.mjs:161`).
  - Een dossier geldt als zakelijk; de toets op privé wordt overgeslagen (`kantoor/offerte-binnen.mjs:151-152`).
  - De keuring van het modelantwoord en de rest van de afhandeling zijn die van KTH-15; het concept vult de bestaande offerte via `offerte_id` (`kantoor/offerte-binnen.mjs:165`).
  - Telt mee in de daglimiet van het Kantoor (`DAGLIMIET` = 50, `kantoor/kern.mjs:228`, `kantoor/motor.mjs:838-840`).
- **Gegevens:** leest `offerte`, `offerte_inkoop`, `mail_threads`, `mail_actie_beleid`; schrijft `offerte.calculator_op` en `calculator_code`, `kantoor_open`.
- **Toets:** `kantoor/toets-dossier.mjs:140-157`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde` stap 6 | `kantoor/dossier.mjs:113` |
| `kantoorTik`, tak `offerte` | `kantoor/motor.mjs:837` |
| `maakOfferteUitMail` | `kantoor/offerte-binnen.mjs:147` |
| `maakOfferte` (lokaal verzoek) | `server.mjs:1809` |
