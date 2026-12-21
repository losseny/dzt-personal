# MLK-26 Het mailfilter: gevraagd, meelezen, reclame (achter een vlag)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een regel per gesprek kijkt naar het nieuwste inkomende bericht en kiest één bak: `spam` (spam of reclame), `info` (meelezen) of `todo` (gevraagd aan mij). Twijfel wordt `todo`.
- **Stand in v1:** schaduw: de taak rekent altijd (`server.mjs:1885`); de lijst gebruikt de uitkomst pas met de flag `mail.filter` (false, `migraties/1360-mail-filter.sql:12`; `mail/routes.mjs:250`, `mail/routes.mjs:276`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de server.
- **Schermen:** de mappen Gevraagd aan mij, Meelezen, Reclame en spam in het losse venster (`mailclient/mail.html:47`); de mappen `aanmij`, `info`, `spam` in de route (`mail/routes.mjs:61-64`).
- **Routes, functie of taak:** taak `mail-filter`, elke `60e3` ms (`server.mjs:1885`); `filterRonde` (`mail/filter.mjs:30-48`); `filterBak` (`mail/filter.mjs:14-27`).
- **Regels:** volgorde: Gmail-spam, het tabblad Reclame, een automatische afzender, de tabbladen Updates, Sociaal of Forums, alleen in Cc, niet in Aan of Cc, een vraag in de eigen tekst of het onderwerp, anders twijfel (`mail/filter.mjs:17-26`). De vraag wordt alleen in de eigen tekst gezocht, niet in citaat of handtekening (`mail/filter.mjs:24`). Per ronde hooguit 500 gesprekken zonder filter of met een nieuwere versie; de tekst tot 20 000 tekens (`mail/filter.mjs:30-39`). In de lijst staat het filter achteraan: na de eigen keuze, de afzenderregel en een regel uit de regeltabel (`mail/filter.mjs:4-5`, `mail/routes.mjs:250`). Schrijft alleen in de eigen tabel, niets in Gmail (`mail/filter.mjs:29`, `mail/filter.mjs:44-45`).
- **Gegevens:** schrijft `mail_filter`; leest `mail_threads`, `mailboxes`, `mail_messages`.
- **Toets:** `mail/toets.mjs:3753-3776`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VRAAG`, `filterBak`, `filterRonde`, taak `mail-filter` | `mail/filter.mjs:10`, `mail/filter.mjs:14`, `mail/filter.mjs:30`, `server.mjs:1885` |
