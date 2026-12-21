# MLN-02 Welke gesprekken: filter en ontdubbelen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ronde kiest met vaste regels welke gesprekken naar het model gaan: zakelijk, met werk volgens de weging of een toezegging van DZT zelf; nog niet gedekt door een taak, to-do of ticket.
- **Stand in v1:** onderdeel van de mailronde (MLN-01), dus schaduw tenzij `mail.ronde` aan staat. `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** geen scherm. De tellingen (`dubbel`, `todo`, `bal_elders`) staan onder Uit mail (`werk/scherm.js:1934`).
- **Routes, functie of taak:** `kandidaten` (`mail/mailronde.mjs:118-127`), `filterReden` (`mail/mailronde.mjs:44-54`), `dubbelReden` (`mail/mailronde.mjs:130-139`), de lus in `mailRonde` (`mail/mailronde.mjs:196-203`).
- **Regels:**
  - Kandidaat: een gesprek in een gewone mailbox (soort `gewoon`) waarvan het laatste bericht (niet verwijderd, niet in spam of prullenbak) na het venster binnenkwam; met de laatste weging (`mail/mailronde.mjs:118-126`).
  - Een gesprek zonder weging telt als privé (`mail/mailronde.mjs:126`).
  - Het filter, op volgorde: privé; bak `spam`; een bounce (afzender `mailer-daemon@` of `postmaster@`) gaat altijd door; mail van het portaal zelf (vast patroon op adressen, namen niet overgenomen); een onderwerp dat op een monitoringmelding lijkt (vast patroon, namen niet overgenomen); een automaat volgens `isAutomaat` uit `mail/acties.mjs`; een inkomend laatste bericht dat de weging niet in de bak `todo` zette (`mail/mailronde.mjs:27-29`, `mail/mailronde.mjs:44-54`, `mail/acties.mjs:108-111`). Een uitgaand laatste bericht (toezegging) gaat zonder bak `todo` door (`mail/mailronde.mjs:52`).
  - Ontdubbelen, op volgorde: een open taak met `extern_bron = 'mail-ronde'` op dit gesprek, of een taak met dezelfde `extern_id` (ook afgerond); een open to-do in de tabel `todo` met dit Gmail-gesprek (niet `Done` of `Archived`); een open ticket uit dit gesprek in `werk_mail` (`mail/mailronde.mjs:130-139`).
  - Na het filter en het ontdubbelen: boven de 30 gesprekken telt de rest als `over_max` (`mail/mailronde.mjs:201`).
  - De to-do-controle leest de tabel `todo`, ook als de flag `todo.postgres` uit staat en de to-do's nog in Notion staan (`mail/mailronde.mjs:134`). `[gecontroleerd]`; zie [knelpunten](../../knelpunten.md).
- **Gegevens:** leest `mail_threads`, `mailboxes`, `mail_messages`, `mail_weging`, `projectstap`, `todo`, `werk_mail`, `werkitem`.
- **Toets:** `mail/toets-mailronde.mjs:31-41` (filter), `mail/toets-mailronde.mjs:114` (tellingen gefilterd, dubbel, todo), `mail/toets-mailronde.mjs:137` (een open taak op het gesprek).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kandidaten`, `filterReden`, `dubbelReden` | `mail/mailronde.mjs:118`, `mail/mailronde.mjs:44`, `mail/mailronde.mjs:130` |
| `isAutomaat` | `mail/acties.mjs:110` |
