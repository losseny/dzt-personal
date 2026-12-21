# BNK-02 De AMEX-afrekening op de bank herkennen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een afschrijving van de bank aan American Express krijgt de soort `amex_afrekening`. Volgens het commentaar is dat het vereffenen van de kaart, geen tweede keer kosten (`bank.mjs:5-6`).
- **Stand in v1:** aan (`bank.mjs:236`).
- **Wie:** wie een bankafschrift inleest (BNK-01).
- **Schermen:** Analyse, kolom Amex-afrekening in de tabel Per maand (`sales/schermen.js:1032-1034`).
- **Routes, functie of taak:** deel van `POST /api/bankinvoer` (`bank.mjs:234-236`); het patroon `AMEX` (`bank.mjs:124`).
- **Regels:**
  - Herkend als het bedrag negatief is en de naam of de omschrijving past op `/american\s*express|\bamex\b/i` (`bank.mjs:124`, `bank.mjs:236`).
  - Zo'n regel telt niet mee in bank uit, de top van uitgaven, de uitgaven per categorie, de lijst om in te delen en het toepassen van regels (`bank.mjs:147`, `bank.mjs:259`, `bank.mjs:273-274`, `bank.mjs:277-278`, `bank.mjs:281`, `bank.mjs:297`, `bank.mjs:320`). Hij staat apart in `amex_afrekening` per maand (`bank.mjs:260`).
  - Alleen bij het inlezen; een bestaande regel wordt niet opnieuw beoordeeld.
- **Gegevens:** schrijft `bank_transactie.soort`.
- **Toets:** `toets.mjs:780` ("Amex-afrekening herkend").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `AMEX` | `bank.mjs:124` |
| de soort bij het inlezen | `bank.mjs:236` |
