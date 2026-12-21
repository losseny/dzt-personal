# BNK-26 Het overzicht vanzelf per mail aan de boekhouder

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur kijkt de server of er een afgelopen afschriftperiode is waarvan elke regel is ingedeeld. Zo ja, dan gaat op een werkdag tussen 09:00 en 18:00 het Excel-overzicht één keer per periode naar het vaste adres van de boekhouder. Een regel, geen AI.
- **Stand in v1:** achter de instelling `amex_fleur_mail` `{ aan }`, beginwaarde aan (`migraties/1330-amex-fleur-mail.sql:11-12`). Staat hij uit, dan schaduw: vastgelegd, er gaat niets weg (`amex/fleurmail.mjs:49-51`).
- **Wie:** de server; aan- en uitzetten op de pc met `node amex/fleurmail.mjs stand|aan|uit` (`amex/fleurmail.mjs:72-83`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `fleurRonde` (`amex/fleurmail.mjs:38-70`); taak `elke('amex-fleur', 60 * 60e3, …)` (`server.mjs:2028-2032`), soort `regel` (`achtergrond.mjs:47`).
- **Regels:**
  - Alleen op maandag tot en met vrijdag, geen feestdag, van 09:00 tot 18:00 in Amsterdam (`verzendmoment`, `amex/fleurmail.mjs:22-27`; `feestdag` uit `mail/planblok.mjs:70`).
  - Perioden vanaf `VANAF` (`'2026-11'`), die voorbij zijn en nog niet verstuurd (`amex/fleurmail.mjs:20`, `amex/fleurmail.mjs:40-44`). Een periode met een open regel of zonder regels wacht (`amex/fleurmail.mjs:48`).
  - Eerst een claim met de stand `bezig`; alleen een periode met de stand `mislukt` of `schaduw` mag opnieuw (`amex/fleurmail.mjs:42`, `amex/fleurmail.mjs:53-56`).
  - Zonder adres of relay: `mislukt` (`amex/fleurmail.mjs:59`). Het overzicht wordt vóór de relay gemaakt; een fout daar is `mislukt` (`amex/fleurmail.mjs:60-62`).
  - De relay krijgt het adres, een onderwerp, een vaste tekst en het Excel-bestand als bijlage (`amex/fleurmail.mjs:64-65`). De uitkomst is `geaccepteerd`, `mislukt` of `onbekend`; een fout in de relay is `onbekend` en wordt nooit opnieuw geprobeerd (`amex/fleurmail.mjs:66-67`, `amex/fleurmail.mjs:42`).
  - Het adres komt alleen uit `instelling` `declaratie_bundel` via `bundelInstelling` (`amex/fleurmail.mjs:41`, `declaraties/bundel.mjs:35`). De relay is de Workspace-relay van de server (`server.mjs:2029`).
  - De vaste tekst noemt de boekhouder en de eigenaar bij naam (`amex/fleurmail.mjs:29-30`, namen niet overgenomen).
  - In tabel en log alleen maand, stand en een korte reden van hooguit 120 tekens (`amex/fleurmail.mjs:57`, `server.mjs:2030`).
- **Gegevens:** leest `amex_transactie`, `instelling`; schrijft `amex_fleur_mail`.
- **Toets:** `amex/toets.mjs:298-324`.
- **Zekerheid:** `[gecontroleerd]`. De stand van de schakelaar in productie is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `fleurRonde`, `verzendmoment`, `fleurInstelling`, `VANAF` | `amex/fleurmail.mjs:38`, `amex/fleurmail.mjs:27`, `amex/fleurmail.mjs:32`, `amex/fleurmail.mjs:20` |
| taak `amex-fleur` | `server.mjs:2028` |
