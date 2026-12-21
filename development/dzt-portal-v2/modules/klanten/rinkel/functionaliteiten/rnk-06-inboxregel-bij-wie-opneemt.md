# RNK-06 Een inboxregel bij wie opneemt

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** neemt een collega een gesprek op van een herkende klant, dan krijgt alleen die collega een regel in de inbox: "Belt: <klant>"
  met de contactpersoon tussen haakjes als die bekend is. De regel verwijst naar de klant.
- **Stand in v1:** aan; geen flag (`rinkel/routes.mjs:32-40`).
- **Wie:** de regel gaat naar een account dat actief is, niet de rol `agent` of `kantoorscherm` heeft en een e-mailadres op het domein van
  DZT heeft (`rinkel/routes.mjs:15`, `rinkel/routes.mjs:35`).
- **Schermen:** geen eigen scherm. De regel staat in de inbox met het label "Aan de lijn" (`inbox/inbox.js:17`) en in het postvak op het
  portaal met het label "Belt" (`portaal/portaal.js:449`); die schermen horen bij andere modules (zie [koppelingen](../koppelingen.md)).
- **Routes, functie of taak:** `POST /api/rinkel/<sleutel>` met `{ id, datetime, answeredBy, … }` (`rinkel/routes.mjs:4-5`); `ontvang`
  (`rinkel/routes.mjs:32-40`); de databasefunctie `inbox_meld` (`migraties/1080-inbox.sql:25-29`).
- **Regels:**
  - `answeredBy` moet tekst zijn; het is het e-mailadres van wie opnam (`rinkel/routes.mjs:4`, `rinkel/routes.mjs:32`).
  - Het id moet in `rinkel_gesprek` staan (dus eerst een herkend inkomend gesprek, RNK-04), anders `onbekend_gesprek` (`rinkel/routes.mjs:33-34`).
  - Het adres wordt op 200 tekens afgekapt en zonder hoofdletters vergeleken met `gebruiker.email`; geen account dat past: `onbekende_opnemer`
    (`rinkel/routes.mjs:35-36`).
  - De regel: soort `beller`, titel `Belt: <klantnaam>` met ` (<contact>)` erachter als er een contact is, `door` leeg, app `service`, pad
    `#klant/<klant_id>`, sleutel `rinkel:<id>` (`rinkel/routes.mjs:37-38`).
  - Eén regel per persoon per sleutel: een tweede keer dezelfde gebeurtenis geeft geen tweede regel (`UNIQUE (gebruiker_id, sleutel)` en
    `ON CONFLICT ... DO NOTHING`, `migraties/1080-inbox.sql:16`, `migraties/1080-inbox.sql:29`). De titel wordt op 300 tekens afgekapt
    (`migraties/1080-inbox.sql:27`).
  - `inbox_meld` schrijft niet als het account niet actief is, de rol `agent` heeft of gelijk is aan `dzt.ik` (`migraties/1080-inbox.sql:28`).
  - Het nummer van de beller staat niet in de regel (`rinkel/routes.mjs:38`).
  - Bij openen gaat de inbox met app `service` naar `/werk` met het pad `#klant/<id>` of naar het adres van Service (`inbox/inbox.js:16`,
    `inbox/inbox.js:129-134`). Het commentaar zegt dat de regel "de tickets van die klant opent in DZT Service" (`rinkel/routes.mjs:5`); wat
    `#klant/<id>` in `/werk` toont, is niet nagelopen `[onbekend]`.
  - Uitkomst `gemeld` (`rinkel/routes.mjs:39`), ook als `inbox_meld` niets schreef.
- **Gegevens:** leest `rinkel_gesprek`, `klant`, `gebruiker`; schrijft `inbox` (via `inbox_meld`).
- **Toets:** `rinkel/toets.mjs:52-58` (regel met klant en contact, geen tweede regel); `rinkel/toets.mjs:61` (`onbekend_gesprek`);
  `rinkel/toets.mjs:62-63` (`onbekende_opnemer` voor een adres buiten het domein).
- **Zekerheid:** `[gecontroleerd]`; wat het pad in Service opent `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het opnemen in `ontvang` | `rinkel/routes.mjs:32` |
| `TEAM` | `rinkel/routes.mjs:15` |
| `inbox_meld` | `migraties/1080-inbox.sql:25` |
| De soort `beller` in `inbox` | `migraties/1082-rinkel.sql:17-18`; `migraties/1105-inbox-breed.sql:7` |
| Labels op het scherm | `inbox/inbox.js:17`, `portaal/portaal.js:449` |
