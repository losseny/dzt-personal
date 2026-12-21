# CMD-40 Naar huis

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij afronden, op de terugweg, in de auto zonder verdere zakelijke afspraak en bij afsluiten toont de kaart hoe lang het
  rijden naar huis is, of er file staat en hoe laat je thuis bent.
- **Stand in v1:** aan.
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de momentkaart en de autostand.
- **Routes, functie of taak:** `naarHuisNodig`, `naarHuisTekst` (`jedag.js:240-255`); `huisCheck` (`app.js:7122-7139`); `POST
  /api/naarhuis` (module vandaag-en-dag, `app.js:7136`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-64](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-64-vertrek-naar-huis-en-flitsmeister.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Nooit een adres: het antwoord is alleen minuten en een tijd (`jedag.js:242`, `app.js:7126`).
  - File vanaf 3 minuten, anders "rustig op de weg" (`jedag.js:244`).
  - De positie gaat alleen mee met toestemming die er al is (`app.js:7134-7135`).
  - Bij openen en daarna hooguit elke 5 minuten, of elke minuut in de autostand op de terugweg (`jedag.js:787-790`, `app.js:7132`).
- **Gegevens:** alleen in het geheugen (`huis`).
- **Toets:** `vandaag/toets.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naarHuisTekst`, `naarHuisNodig` | `jedag.js:244-255` |
| `huis`, `huisCheck` | `app.js:7128-7139` |
