# PUI-27 De mails van het online akkoord

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal stuurt de uitnodiging en de code als vaste mail via de relay van Mijn DZT; elke mail wordt eerst vastgelegd en daarna krijgt hij een stand.
- **Stand in v1:** schaduw: met de flag `oplevering.akkoord.mail` uit (beginwaarde false) krijgt de mail de stand `schaduw` en gaat er niets weg (`oplevering/akkoord.mjs:77`, `migraties/1290-oplevering-akkoord.sql:64-66`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; volgt op PUI-24 en PUI-25.
- **Schermen:** de stand per uitnodiging in het vak Online akkoord (`oplevering/scherm.js:44`, `oplevering/scherm.js:48`).
- **Routes, functie of taak:** `mail` in `maakOpleverAkkoord` (`oplevering/akkoord.mjs:63-85`), via `setImmediate` na het antwoord (`oplevering/akkoord.mjs:138`, `oplevering/akkoord.mjs:158`); teksten in `TEKST` (`oplevering/akkoord.mjs:32-52`); de relay is `klantRelay` (`server.mjs:481-485`).
- **Regels:**
  - De mail wacht tot de uitnodiging in de database staat: hooguit 20 keer 250 ms; anders gaat er niets weg (`oplevering/akkoord.mjs:67-75`).
  - Eerst een rij `bezig`, dan `schaduw`, `geaccepteerd`, `mislukt` of `onbekend`; een ingetrokken uitnodiging of geen relay is `mislukt` (`oplevering/akkoord.mjs:76-83`). Nooit opnieuw (`oplevering/akkoord.mjs:61`).
  - Alleen de projectnaam en de code komen in de tekst, nooit tekst van een scherm of model (`oplevering/akkoord.mjs:31`).
  - In `oplevering_mail` alleen ids, soort, stand en een reden van hooguit 120 tekens (`oplevering/akkoord.mjs:65`, `migraties/1290-oplevering-akkoord.sql:36-43`).
  - De mail gooit nooit een fout (`oplevering/akkoord.mjs:62`, `oplevering/akkoord.mjs:84`).
- **Gegevens:** schrijft `oplevering_mail`; leest `oplevering_uitnodiging`.
- **Toets:** `oplevering/toets.mjs:259`.
- **Zekerheid:** `[gecontroleerd]`; `klantportaal/klantmail.mjs` (`maakMail`) en de relay niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mail`, `TEKST`, `AKKOORD_VLAG` | `oplevering/akkoord.mjs:63`, `oplevering/akkoord.mjs:32`, `oplevering/akkoord.mjs:23` |
| `maakOpleverAkkoord` in de server | `server.mjs:485` |
