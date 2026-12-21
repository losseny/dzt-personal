# KTH-17 Melding offerteaanvraag met knop en voorgekozen klant

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een geplande mailactie `prijsaanvraag` schrijft de secretaris in het Kantoor dat er een offerteaanvraag binnen is en vraagt of de calculator prijsaanvragen aan de leveranciers als concept klaarzet. Er is altijd een knop. Hoort het domein van de klant bij precies één klant, dan is die voorgekozen.
- **Stand in v1:** alleen met het beleid `prijsaanvraag` op `aan` (`kantoor/prijsaanvraag.mjs:145`; beginwaarde `schaduw`, `migraties/123-mail-offerteaanvraag.sql:7`) en het recht `prijsaanvraag` van de secretaris in `kantoor_recht` niet op `uit` (`kantoor/motor.mjs:1134-1135`). De stand in productie is `[onbekend]`.
- **Wie:** het bericht komt van de secretaris en is gericht aan de eigenaar, met de knop in `actie` (`kantoor/prijsaanvraag.mjs:156`). Wie de knop mag gebruiken, staat niet op die regel `[onbekend]`.
- **Schermen:** het gesprek van de secretaris in het Kantoor; via `over` (`vraag:<thread>`) ook het startscherm als de aanvraag urgent is (`kantoor/prijsaanvraag.mjs:155-156`, module command).
- **Routes, functie of taak:** `zoekAanvragen` (`kantoor/prijsaanvraag.mjs:139-146`), `klantVoorAanvraag` (`kantoor/prijsaanvraag.mjs:169-176`), `meldingAanvraag` (`kantoor/prijsaanvraag.mjs:152-159`), in `meldRonde` (`kantoor/motor.mjs:1131-1141`); de knop via `POST /api/kantoor` en `doeZelf` (`kantoor/motor.mjs:574-577`).
- **Regels:**
  - Mailacties `prijsaanvraag` met stand `gepland` uit de laatste zeven dagen, op een gesprek dat gewogen is en niet privé (`kantoor/prijsaanvraag.mjs:143-145`).
  - Eén melding per mailactie (`kantoor_gemeld` soort `prijsaanvraag`, `kantoor/motor.mjs:1136`); het id is een hash van de actie (`kantoor/motor.mjs:1138`).
  - De klant: het domein van de eerste inkomende mail hoort via een eerder dossier of via een offerte die naar dat domein werd gemaild bij precies één klant; anders geen voorkeuze (`kantoor/prijsaanvraag.mjs:169-176`).
  - De tekst noemt de leveranciers uit `LEVERANCIERS`, zonder en met eigen merken (`kantoor/prijsaanvraag.mjs:153-154`, `kantoor/prijsaanvraag.mjs:157`).
  - Bij Ja moet er een klant zijn, anders 400 (`kantoor/routes.mjs:152-154`); dan een opdracht in `kantoor_open` voor de calculator (`kantoor/motor.mjs:574-577`).
- **Gegevens:** leest `mail_actie`, `mail_threads`, `mail_weging`, `mail_actie_beleid`, `mail_messages`, `offerte`, `offerte_mail`, `kantoor_recht`; schrijft `kantoor_gemeld`, `kantoor_bericht`, `kantoor_open`.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:215-246`, `kantoor/toets-prijsaanvraag.mjs:335-358`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zoekAanvragen`, `meldingAanvraag`, `klantVoorAanvraag` | `kantoor/prijsaanvraag.mjs:139`, `kantoor/prijsaanvraag.mjs:152`, `kantoor/prijsaanvraag.mjs:169` |
| Meldronde, blok offerteaanvraag | `kantoor/motor.mjs:1131` |
