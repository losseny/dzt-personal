# BNK-07 Geldinzicht lezen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één antwoord met de cijfers voor de schermen Geld en Analyse: per maand in en uit, saldo per rekening, openstaande facturen, hoe actueel de bronnen zijn, de grootste uitgaven, uitgaven per categorie, wat nog in te delen is, wat op iemand wacht en de betalingsvoorstellen.
- **Stand in v1:** aan (`bank.mjs:254-288`).
- **Wie:** `geld.lezen` (`bank.mjs:214`, `bank.mjs:255`).
- **Schermen:** Geld, Overzicht (`sales/schermen.js:1047`); Analyse (`sales/schermen.js:1001`). Command zet de route klaar voor offline lezen (`app.js:5289`).
- **Routes, functie of taak:** `GET /api/geld` (`bank.mjs:254`).
- **Regels:**
  - `maanden`: de huidige kalendermaand en de vijf ervoor, met bank in, bank uit zonder AMEX-afrekening, de AMEX-afrekening, AMEX-uitgaven (positief, niet privé) en AMEX terug (negatief, niet privé) (`bank.mjs:256-263`). AMEX-regels die nog niet zijn ingedeeld tellen mee (`IS DISTINCT FROM 'prive'`, `bank.mjs:261-262`).
  - `saldi`: per rekening het eindsaldo van het laatste afschrift met saldo (`bank.mjs:264-265`).
  - `open`: aantal en som van de open facturen, met vervallen apart (`bank.mjs:267-270`), met `OPEN_CENT` (BNK-13).
  - `actueel`: laatste boekdatum van de bank, laatste datum van AMEX, aantal afschriften dat niet sluit (`bank.mjs:271-272`).
  - `top`: de tien grootste tegenpartijen van bank uit in de laatste 90 dagen (`bank.mjs:273-274`).
  - `perCategorie`: de huidige maand en de twee ervoor, bank uit zonder AMEX-afrekening plus AMEX niet privé, per categorie of "Nog niet ingedeeld" (`bank.mjs:276-280`).
  - `te_categoriseren`: bankafschrijvingen zonder categorie plus zakelijke AMEX-regels zonder categorie (`bank.mjs:281-282`).
  - `wacht`: ingediende urenweken, declaraties zonder bon en conceptfacturen (`bank.mjs:284-286`).
  - `voorstellen`: zie BNK-03 (`bank.mjs:287`).
  - Geen winst en geen volledig saldo (commentaar `bank.mjs:252-253`).
- **Gegevens:** leest `bank_transactie`, `bank_afschrift`, `amex_transactie`, `geld_categorie`, `factuur`, `klant`, `uur_week`, `declaratie`.
- **Toets:** `toets.mjs:783-787`, `toets.mjs:813`, `toets.mjs:2930-2934`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/geld'` | `bank.mjs:254` |
| offline klaarzetten | `app.js:5289` |
