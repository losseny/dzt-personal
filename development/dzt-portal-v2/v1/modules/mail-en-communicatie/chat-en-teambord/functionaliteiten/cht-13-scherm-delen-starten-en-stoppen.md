# CHT-13 Scherm delen starten en stoppen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in een gesprek met één collega je scherm delen, zodat de collega kan meekijken; delen en kijken kun je allebei stoppen. De server bewaart nooit beeld, alleen wie met wie deelde.
- **Stand in v1:** achter de flag `scherm.delen` (beginwaarde false, `migraties/1346-scherm-delen.sql:17-19`). Uit: geen knop en de routes geven 404 (`chat/routes.mjs:61`, `chat/routes.mjs:108`, `chat/routes.mjs:120`).
- **Wie:** de twee leden van een gesprek zonder naam met precies twee leden (`ander`, `chat/routes.mjs:50-52`); in een groep 400 (`chat/routes.mjs:122`).
- **Schermen:** de balk boven het gesprek met "Deel je scherm", "Meekijken met <voornaam>" of "Stoppen" (`schermKnoppen`, `werk/scherm.js:4698-4708`); de knop verschijnt alleen als de browser `getDisplayMedia` kent (`werk/scherm.js:4706`).
- **Routes, functie of taak:** `GET /api/chat/:id/scherm` zonder `sessie` geeft de stand (`chat/routes.mjs:105-110`); `POST /api/chat/:id/scherm` met `{ actie: 'start' }` of `{ actie: 'stop', sessie }` (`chat/routes.mjs:118-144`); de stand komt ook mee in `GET /api/chat/:id` (`schermStand`, `chat/routes.mjs:60-64`, `chat/routes.mjs:211`). Signalen: CHT-14.
- **Regels:**
  - Start stopt eerst wat in dit gesprek nog open of gestart was: er deelt er steeds één (`chat/routes.mjs:124-125`).
  - Start maakt een rij in `scherm_sessie` met `door` en `kijker` en plaatst een vast bericht in het gesprek, zodat de collega een inbox-regel krijgt (`chat/routes.mjs:126-128`).
  - Audit `scherm.start` met het gesprek, `scherm.stop` bij stoppen van een open of gestarte sessie (`chat/routes.mjs:129`, `chat/routes.mjs:138-141`).
  - Stoppen mag de deler en de kijker (`chat/routes.mjs:135`).
  - Verlopen: bij het lezen van de stand gaat een sessie die meer dan `OPEN_MIN` (10) minuten open staat, of meer dan `MAX_UUR` (2) uur gestart is, naar `verlopen` (`chat/routes.mjs:20`, `chat/routes.mjs:53-56`).
  - Uitkomsten: `open`, `gestart`, `gestopt`, `verlopen` (`migraties/1346-scherm-delen.sql:13`).
  - Het scherm vraagt de browser om een scherm met 15 beelden per seconde zonder geluid; stoppen in de balk van de browser stopt ook het delen (`werk/scherm.js:4746`, `werk/scherm.js:4751`).
  - Eén tabblad deelt of kijkt tegelijk (`werk/scherm.js:4744`, `werk/scherm.js:4759`).
- **Gegevens:** schrijft `scherm_sessie`, `chat_bericht`, `audit_event`.
- **Toets:** `chat/toets.mjs:98` (schakelaar uit), `chat/toets.mjs:108` (vast bericht), `chat/toets.mjs:131` (stoppen), `chat/toets.mjs:136` (opnieuw delen en verlopen), `chat/toets.mjs:143` (logboek en audit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ander`, `lopend`, `schermStand` | `chat/routes.mjs:51`, `chat/routes.mjs:54`, `chat/routes.mjs:60` |
| `'POST /api/chat/:id/scherm'` | `chat/routes.mjs:118` |
| `schermKnoppen`, `deelScherm`, `stopScherm` | `werk/scherm.js:4698`, `werk/scherm.js:4743`, `werk/scherm.js:4709` |
