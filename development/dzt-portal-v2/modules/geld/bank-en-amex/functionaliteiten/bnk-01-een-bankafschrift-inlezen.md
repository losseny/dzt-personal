# BNK-01 Een bankafschrift inlezen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bankbestand van ABN AMRO inlezen, als CAMT.053 (XML) of als tab-gescheiden tekstbestand (TXT). Elke transactie komt één keer binnen; per afschrift controleert het portaal of begin- en eindsaldo aansluiten op de regels.
- **Stand in v1:** aan; geen flag in de route (`bank.mjs:217-250`).
- **Wie:** `bank.import` (`bank.mjs:218`). Alleen het account van de eigenaar houdt dit recht (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** Analyse, blok Bankafschrift inlezen (`/sales#analyse`, `sales/schermen.js:1006-1012`, `sales/schermen.js:1039-1041`).
- **Routes, functie of taak:** `POST /api/bankinvoer` (`bank.mjs:217`); `leesBankBestand`, `leesCamt053`, `leesAbnTab`, `leesXml`, `sleutels`.
- **Regels:**
  - Bestand en bestandsnaam (hooguit 200 tekens) zijn verplicht (`bank.mjs:219`). De server leest voor deze route een verzoek tot 12.000.000 tekens (`server.mjs:1621`).
  - Formaat: begint de tekst met `<`, dan CAMT.053, anders het ABN-tekstbestand (`bank.mjs:122`).
  - CAMT.053: zonder `BkToCstmrStmt` een 400 (`bank.mjs:50`). Alleen posten met status `BOOK` of zonder status (`bank.mjs:60`). De tegenpartij is bij een afschrijving de crediteur, bij een bijschrijving de debiteur (`bank.mjs:63-64`). Omschrijving hooguit 500 tekens (`bank.mjs:65`). Referentie is `AcctSvcrRef`, nooit de `EndToEndId` (`bank.mjs:71-72`). Elke regel heeft een boekdatum (`bank.mjs:75`). Beginsaldo `OPBD` of `PRCD`, eindsaldo `CLBD`; sluitend is begin plus de regels gelijk aan eind, of leeg zonder saldi (`bank.mjs:76-82`).
  - ABN-tekstbestand: minstens acht kolommen, tab-gescheiden (`bank.mjs:100`); datum als JJJJMMDD (`bank.mjs:96`, `bank.mjs:103`); tegenpartij uit `/IBAN/` en `/NAME/`, uit "IBAN: … Naam: …" of de naam na `BEA` of `GEA` (`bank.mjs:104-107`). Eén afschrift per rekening; sluitend als elke regel klopt en aansluit op de vorige (`bank.mjs:114-118`). Het afschrift krijgt de id `abn:<eerste datum>:<laatste datum>` (`bank.mjs:117`).
  - De eigen XML-lezer haalt namespace-voorvoegsels weg en weigert een onvolledig bestand (`bank.mjs:19-39`); een entiteit buiten Unicode blijft staan (`bank.mjs:14-18`).
  - Hooguit 50.000 regels (`bank.mjs:223`). Het bestand gaat met sha256 in `bank_import` (`bank.mjs:224-226`).
  - Een afschrift heeft de sleutel rekening, id, van en tot; een bestaand afschrift wordt overgeslagen (`bank.mjs:230-231`).
  - Een transactie heeft de sleutel `ref:<rekening>:<referentie>`, anders een sha256 van de regel met een volgnummer bij gelijke regels in één afschrift (`bank.mjs:152-159`); een bestaande sleutel wordt overgeslagen (`bank.mjs:234-236`).
  - Een afschrift dat niet sluit wordt niet geweigerd maar gemeld in `waarschuwingen` (`bank.mjs:245-247`). Het antwoord geeft per afschrift nieuw en overgeslagen (`bank.mjs:248-249`).
  - Daarna: de AMEX-afrekening herkennen (BNK-02), onthouden categorieën toepassen (BNK-10, `bank.mjs:240`) en sterke matches op betaald (BNK-05, `bank.mjs:241`).
  - Audit `bank.import` met aantallen en de sha256 (`bank.mjs:244`).
- **Gegevens:** schrijft `bank_import`, `bank_afschrift`, `bank_transactie`.
- **Toets:** `toets.mjs:750` (blok bankafschrift), `toets.mjs:2889` (geldfixes: posten zonder referentie, opnieuw inlezen), `financien/toets.mjs:50` (ABN-tekstbestand).
- **Zekerheid:** `[gecontroleerd]`. Of een echte export van ABN AMRO sluit, is `[onbekend]` (commentaar `bank.mjs:245`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/bankinvoer'` | `bank.mjs:217` |
| `leesXml`, `leesCamt053`, `leesAbnTab`, `leesBankBestand` | `bank.mjs:19`, `bank.mjs:47`, `bank.mjs:92`, `bank.mjs:122` |
| `sleutels` | `bank.mjs:152` |
| invoer op het scherm | `sales/schermen.js:1006` |
