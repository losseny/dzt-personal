# BNK-15 Het AMEX-afschrift als PDF lezen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het maandafschrift van American Express als PDF omzetten in regels. Een regel, geen AI: de woorden met hun plek uit de PDF, op vaste kolommen. Sluit de som niet op de kop van het afschrift, dan wordt er niets ingelezen.
- **Stand in v1:** aan (`amex/pdf.mjs:19-107`), gebruikt door `POST /api/amexinvoer` (`ritten.mjs:390`).
- **Wie:** zie BNK-14.
- **Schermen:** geen eigen scherm; het invoerveld van AMEX neemt `.pdf` aan (`sales/schermen.js:1179-1182`).
- **Routes, functie of taak:** `pdfWoorden` (`amex/pdf.mjs:19`), `leesAfschrift` (`amex/pdf.mjs:63`), `rijen` (`amex/pdf.mjs:47`).
- **Regels:**
  - `pdfWoorden` start Python met PyMuPDF uit `offertekit/pylib` (`amex/pdf.mjs:13-16`, `amex/pdf.mjs:24`). Het pad naar Python komt uit `UREN_PYTHON` of staat vast in de code met een gebruikersnaam (`amex/pdf.mjs:12`, namen niet overgenomen).
  - Hooguit 60 seconden (`amex/pdf.mjs:24`) en hooguit `1 << 25` bytes uitvoer (`amex/pdf.mjs:29`). Niet gestart, te lang of te veel is een 503; een andere fout is een 400 (`amex/pdf.mjs:25-33`).
  - De periode komt uit de rij die met "Periode:" begint (`amex/pdf.mjs:65-68`); de kop met `=` en minstens vier bedragen geeft crediteringen en debiteringen (`amex/pdf.mjs:70-72`).
  - Regels staan in de secties "Nieuwe transacties voor" en "Overige Transacties" tot "Totaal" (`amex/pdf.mjs:78-79`). Een transactierij begint met twee datums op vaste plekken (`amex/pdf.mjs:81`). Het bedrag staat vanaf x 470, de omschrijving tussen x 150 en 370 (`amex/pdf.mjs:43-44`, `amex/pdf.mjs:87-91`). `CR` maakt het bedrag negatief (`amex/pdf.mjs:92`, `amex/pdf.mjs:99`).
  - De betaling van het vorige afschrift telt mee in de controle maar wordt geen regel (`amex/pdf.mjs:94`).
  - Datum: de transactiedatum als die in de periode valt, anders de verwerkingsdatum, anders de dichtstbijzijnde grens van de periode (`amex/pdf.mjs:97-98`).
  - Sleutel: sha256 van bron, datum, omschrijving en bedrag met een volgnummer (`amex/pdf.mjs:99-101`).
  - De som van de afschrijvingen moet gelijk zijn aan de debiteringen en die van de bijschrijvingen aan de crediteringen; anders 400 en niets ingelezen (`amex/pdf.mjs:103-104`). Zonder regels ook 400 (`amex/pdf.mjs:105`).
- **Gegevens:** geen; levert regels aan BNK-14.
- **Toets:** `amex/toets.mjs:38-64`.
- **Zekerheid:** `[gecontroleerd]`. Of de vaste kolommen passen op elk echt afschrift, is `[onbekend]` (commentaar `amex/pdf.mjs:61`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pdfWoorden`, `rijen`, `leesAfschrift` | `amex/pdf.mjs:19`, `amex/pdf.mjs:47`, `amex/pdf.mjs:63` |
| kolommen | `amex/pdf.mjs:44` |
