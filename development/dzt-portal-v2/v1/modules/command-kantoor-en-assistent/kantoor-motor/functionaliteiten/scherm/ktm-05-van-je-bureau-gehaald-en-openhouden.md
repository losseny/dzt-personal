# KTM-05 Van je bureau gehaald en openhouden

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een mailvraag die is afgehandeld (beantwoord, gearchiveerd, verwijderd, geen vraag meer, of waarin de eigenaar alleen in Cc staat) gaat van het bureau van de secretaris, met één melding per ronde. Een vraag die alleen in Cc stond, kan de eigenaar terughalen tot het volgende bericht.
- **Stand in v1:** achter de flag `kantoor.afgehandeld` (beginwaarde false, `migraties/508-kantoor-afgehandeld.sql:6-7`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** de lijst "Van je bureau gehaald" met Terughalen bij alleen-Cc (`app.js:10422-10425`).
- **Routes, functie of taak:** `GET /api/kantoor`, veld `gehaald` (`kantoor/routes.mjs:70-71`); `POST /api/kantoor {openhouden, versie}` (`kantoor/routes.mjs:541-546`); in de meldronde (`kantoor/motor.mjs:1072-1108`); `afgehandeld` (`kantoor/bronnen.mjs:411-454`); `vanBureau` (`kantoor/bronnen.mjs:457-460`).
- **Regels:** de reden komt in vaste volgorde: klaar, verwijderd of gearchiveerd, beantwoord, weging loopt achter (dan niets), nieuw zonder vraag, alleen-cc (`kantoor/bronnen.mjs:445-450`). Gearchiveerd alleen als de Gmail-sync in delta staat (`kantoor/bronnen.mjs:417`, `kantoor/bronnen.mjs:446`). Alleen-Cc: in Cc en niet in Aan en de voornaam staat niet in de vraag of de nieuwe tekst (`kantoor/bronnen.mjs:443-444`). Alleen-Cc gaat pas van het bureau als het gemeld is (`kantoor/bronnen.mjs:353-356`). De melding, de gedaan-markeringen en de rijen in `kantoor_gemeld` gaan in één transactie (`kantoor/motor.mjs:1083-1101`); hooguit 12 regels met een onderwerp van hooguit 80 tekens, privé zonder onderwerp (`kantoor/kern.mjs:880-889`). Openhouden geldt voor één versie en schrijft niets in DZT Mail (`kantoor/routes.mjs:540-545`). Kon DZT Mail niet gelezen worden, dan niets (`kantoor/motor.mjs:1074-1075`, `kantoor/motor.mjs:1055`). Audit `kantoor.openhouden` (`kantoor/routes.mjs:544`).
- **Gegevens:** schrijft `kantoor_gemeld` (soorten `afgehandeld` en `openhouden`), `kantoor_bericht`; leest `mail_threads`, `mailboxes`, `gmail_sync_state`, `gebruiker`, `app_users`, `mail_bak`, `mail_weging`, `mail_messages`.
- **Toets:** `kantoor/toets.mjs:1518`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `afgehandeld`, `vanBureau`, `waaromWeg`, `meldingAfgehandeld`, tak `openhouden` | `kantoor/bronnen.mjs:411`, `kantoor/bronnen.mjs:457`, `kantoor/kern.mjs:868`, `kantoor/kern.mjs:881`, `kantoor/routes.mjs:541` |
