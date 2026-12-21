# CMD-39 Volg mijn rit

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onderweg naar een afspraak kan de gebruiker zijn positie laten volgen; de server rekent de resterende rijtijd en de kaart en de
  autostand tonen "Live: nog N min rijden, aankomst …".
- **Stand in v1:** aan, na de tik op Volg mijn rit; daarna vanzelf zolang de toestemming er is (`app.js:7141-7147`).
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de regel onder de momentkaart (`app.js:7251-7252`) en de knop in de autostand (`app.js:7213`).
- **Routes, functie of taak:** `rit`, `ritStart`, `ritPositie`, `ritStop`, `ritTekst`, `ritNaOpening` (`app.js:7021`, `app.js:7044-7076`,
  `app.js:7141-7147`); `POST /api/onderweg` (module vandaag-en-dag, `app.js:7057`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-64](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-64-vertrek-naar-huis-en-flitsmeister.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - De positie alleen in het geheugen van de pagina, nooit in `localStorage`, de kopie of een log; bewaard wordt alleen dat hij wil volgen
    (`localStorage` `dzt-rit-volgen`) (`app.js:7014-7020`, `app.js:7044`).
  - Naar de server hooguit elke minuut met de autostand, anders elke twee minuten (`jedag.js:787-790`, `app.js:7054`).
  - Stopt als het startscherm niet meer in beeld is of het moment niet onderweg is (`app.js:7053`, `app.js:7142`).
  - Geen toestemming: stoppen met een melding (`app.js:7068-7073`); budget op, geen doel of geen route: een vaste zin (`app.js:7059`).
- **Gegevens:** `localStorage` `dzt-rit-volgen`.
- **Toets:** geen toets gevonden voor de pagina; de tijden in `vandaag/toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rit` en de functies | `app.js:7021`, `app.js:7044-7076` |
| `ritNaOpening` | `app.js:7141-7147` |
| `verversMs`, `verversNu` | `jedag.js:787-792` |
