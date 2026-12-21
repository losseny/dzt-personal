# MLW-38 De herstelkopieën na dertig dagen wissen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur wist een taak de versleutelde kopieën waarvan de bewaartermijn voorbij is. De rij met id's blijft.
- **Stand in v1:** aan; geen flag (`server.mjs:2220-2221`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de taak `conceptkopie-opruimen` elke 3600e3 ms, soort `regel` (`server.mjs:2221`, `achtergrond.mjs:44`); `wisOudeKopieen` (`mail/verwijder.mjs:186-189`).
- **Regels:** `kopie` en `kop` op NULL waar `wis_na <= now()` (`mail/verwijder.mjs:187`). De app mag geen rijen wissen (`migraties/137-mail-concept-verwijderd.sql:29-34`).
- **Gegevens:** schrijft `mail_concept_verwijderd`.
- **Toets:** `mail/toets.mjs:3409-3412`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wisOudeKopieen`, de taak | `mail/verwijder.mjs:186`, `server.mjs:2221` |
