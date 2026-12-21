# BNK-10 Onthouden categorieën vanzelf toepassen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na elke import van de bank of van AMEX krijgen nieuwe uitgaven zonder categorie de onthouden categorie van hun tegenpartij.
- **Stand in v1:** aan (`bank.mjs:135-150`).
- **Wie:** geen eigen recht; loopt mee met de import.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `pasRegelsToe` (`bank.mjs:135`), aangeroepen in `POST /api/bankinvoer` (`bank.mjs:240`) en in `POST /api/amexinvoer` (`ritten.mjs:408`).
- **Regels:**
  - Zonder onthouden regels gebeurt er niets (`bank.mjs:137`).
  - Bank: afschrijvingen zonder categorie, niet de AMEX-afrekening (`bank.mjs:147`).
  - AMEX: regels met een positief bedrag zonder categorie, ongeacht of ze zakelijk, privé of nog niet ingedeeld zijn (`bank.mjs:148`).
  - Eén UPDATE per categorie (`bank.mjs:138-146`).
  - Geen audit.
- **Gegevens:** leest `geld_regel`; schrijft `bank_transactie.categorie_id`, `amex_transactie.categorie_id`.
- **Toets:** `toets.mjs:811-812`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pasRegelsToe` | `bank.mjs:135` |
