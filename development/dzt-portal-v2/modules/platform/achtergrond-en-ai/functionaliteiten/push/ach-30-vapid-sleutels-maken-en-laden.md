# ACH-30 VAPID-sleutels maken en laden

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server ondertekent elk pushbericht met één sleutelpaar (VAPID). Het paar wordt één keer gemaakt vanaf de opdrachtregel, staat in de geheimenstore en wordt bij de start van de server gelezen.
- **Stand in v1:** aan; zonder sleutels is er geen push (`server.mjs:1717`, `server.mjs:1728`).
- **Wie:** het maken: wie op de server een opdrachtregel heeft.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `maakVapidSleutels()` (`push.mjs:30-34`); de opdracht `push` van `scripts/mail.mjs:51-59`; het lezen in `server.mjs:1728`.
- **Regels:**
  - Het paar is een sleutel op de kromme `prime256v1`; de publieke sleutel als base64url van 65 bytes, de geheime sleutel als base64 (`push.mjs:31-33`).
  - De opdracht `push` maakt geen nieuw paar als er al een geheim `vapid` is (`scripts/mail.mjs:52-53`).
  - De server leest het geheim `vapid` als JSON; bij een fout of zonder geheim is de waarde leeg (`server.mjs:1728`).
  - De server geeft de routes `push: { publiek, vapid, contact }` mee met het e-mailadres van de eigenaar als contact, en geeft `vapid` aan de rondes die pushen (`server.mjs:1767`, `server.mjs:1907`).
- **Gegevens:** het geheim `vapid` in de geheimenstore; geen tabel.
- **Toets:** de toetsen maken een eigen paar met `maakVapidSleutels` (`mail/toets.mjs:1034`, `locatie/toets.mjs:250`, `fit/toets.mjs:128`, `learning/toets.mjs:782`, `meldingen/toets.mjs:22`).
- **Zekerheid:** `[gecontroleerd]`. `geheimen.mjs` is niet gelezen; of er in productie sleutels zijn is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakVapidSleutels` | `push.mjs:30` |
| De opdracht `push` | `scripts/mail.mjs:51` |
| Het lezen bij de start | `server.mjs:1728` |
