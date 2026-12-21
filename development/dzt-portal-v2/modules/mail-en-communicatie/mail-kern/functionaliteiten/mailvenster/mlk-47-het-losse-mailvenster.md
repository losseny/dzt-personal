# MLK-47 Het losse mailvenster `/mail`

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** DZT Mail als eigen app, te installeren in de browser: mailbox en map kiezen, lezen, het project koppelen, beantwoorden, allen beantwoorden, doorsturen, een nieuwe mail, antwoorden met AI (getypt of ingesproken), Klaar met Ongedaan, bewaren in Gmail, weggooien en versturen met bevestiging en tien seconden Ongedaan.
- **Stand in v1:** aan. Op het portaal staat `/mail` niet in `PORTAAL_SCHIL`, dus daar alleen voor de eigenaar (`server.mjs:1189`, `server.mjs:268`, `mailclient/scherm.js:2`). `[gecontroleerd]`.
- **Wie:** wie het pad mag openen; versturen alleen onder de voorwaarden van Verstuur (MLK-49).
- **Schermen:** `/mail` (`mailclient/mail.html`, `mailclient/scherm.js`, `mailclient/mail.webmanifest`); geserveerd als `/mail`, `/mail.js` en `/mail.webmanifest` (`server.mjs:1190-1191`). In het menu als Mail (`dzt-schil.js:680`).
- **Routes, functie of taak:** gebruikt `GET /api/v1/mailboxes`, `GET /api/v1/inbox`, `GET /api/v1/threads/:id`, `POST /api/v1/threads/:id/read`, `POST /api/v1/threads/:id/done`, `POST /api/v1/threads/:id/project`, `POST /api/v1/threads/:id/projectvoorstel` en `/beslis`, `POST /api/v1/threads/:id/ai-draft`, `GET` en `POST /api/v1/drafts`, `PATCH /api/v1/drafts/:id`, `POST /api/v1/drafts/:id/gmail`, `POST /api/v1/drafts/:id/discard`, `GET /api/v1/concepten`, `POST /api/v1/concepten/:id/verstuur` en buiten DZT Mail `/api/werkprojecten` en `/api/agendakoppeling` (`mailclient/scherm.js:33-305`).
- **Regels:** alleen eigen gewone mailboxen (`mailclient/scherm.js:34`). De lijst kijkt elke 15 000 ms stil mee zolang het venster zichtbaar is en er geen tweede pagina geladen is (`mailclient/scherm.js:301`). Citaat en handtekening ingeklapt (`mailclient/scherm.js:58-63`). Gelezen alleen met het leesbewijs (`mailclient/scherm.js:92-96`). Een samenvatting alleen als die van het model komt (`mailclient/scherm.js:82-83`). Versturen: eerst bewaren en in Gmail zetten, dan de kaart uit de conceptenstapel, de stand van Verstuur, een waarschuwing bij al beantwoord, een tweeling of een nieuw adres, de bevestiging met aan, cc en onderwerp en 10 s aftellen met Ongedaan (`mailclient/scherm.js:226-280`). Een onbekende uitkomst wordt niet opnieuw geprobeerd (`mailclient/scherm.js:272-278`). Inspreken met de spraakherkenning van de browser in het Nederlands (`mailclient/scherm.js:170-185`). `/mail#<id>` opent meteen dat gesprek (`mailclient/scherm.js:302-304`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het venster gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laadBoxen`, `laadLijst`, `toon`, `koppelBlok`, `aiVak`, `micKnop`, `klaar`, `opstellen` | `mailclient/scherm.js:32`, `mailclient/scherm.js:40`, `mailclient/scherm.js:65`, `mailclient/scherm.js:104`, `mailclient/scherm.js:149`, `mailclient/scherm.js:170`, `mailclient/scherm.js:187`, `mailclient/scherm.js:197` |
| `STUUR_NEE`, `verstuur`, `telAf` | `mailclient/scherm.js:9`, `mailclient/scherm.js:226`, `mailclient/scherm.js:260` |
