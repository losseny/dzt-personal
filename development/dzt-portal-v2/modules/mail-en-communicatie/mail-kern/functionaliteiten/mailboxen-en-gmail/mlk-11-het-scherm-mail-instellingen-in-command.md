# MLK-11 Het scherm Mail-instellingen in Command

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met per mailbox de stand en de knoppen: verbinden, bijwerken, verbreken, folders kiezen, archiveren in Gmail toestaan, meldingen op dit toestel en de handtekening. Daarbij de supportmailbox, de toestemming voor het potlood en de toestemming voor Verstuur.
- **Stand in v1:** aan voor wie `mail.gebruiken` heeft; het scherm staat onder `#mail/instellingen` en ook onder Instellingen (`app.js:3150`). Een rode melding als `mail.gmail` uit staat of Gmail niet is ingericht (`app.js:4377-4378`). `[gecontroleerd]`.
- **Wie:** iedereen met `mail.gebruiken`; knoppen per mailbox alleen voor een `editor` (`app.js:4384`); de potlood- en verstuurtoestemming alleen voor de eigenaar (`app.js:4413-4414`).
- **Schermen:** Command `#mail/instellingen` (`app.js:4365-4416`).
- **Routes, functie of taak:** `toonMailInstellingen` roept `GET /api/v1/mailboxes` en `GET /api/v1/signatures` aan (`app.js:4367`); de knoppen gebruiken de routes van MLK-03 tot MLK-08 en MLK-44; `potloodVak` en `verstuurVak` gebruiken `/api/agendakoppeling` (`app.js:4323-4363`), dat buiten deze module ligt.
- **Regels:** verbinden en de archieftoestemming alleen op de server zelf (`app.js:4368`, `app.js:4385-4386`, `app.js:4394-4397`). Folders, archief, push en handtekening niet bij de supportmailbox (`app.js:4390-4399`). Zonder mailbox: met `canRegister` de knop Mijn mailbox aanwijzen, anders "Vraag een admin" (`app.js:4400-4406`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonMailInstellingen`, `MAILUITKOMST`, `syncRegel`, `folderKeuze`, `pushVak`, `potloodVak`, `verstuurVak` | `app.js:4365`, `app.js:3322`, `app.js:3348`, `app.js:4261`, `app.js:4285`, `app.js:4323`, `app.js:4345` |
