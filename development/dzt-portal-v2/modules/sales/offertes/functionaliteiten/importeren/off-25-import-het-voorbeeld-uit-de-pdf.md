# OFF-25 Import: het voorbeeld uit de PDF

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bestaande offerte-PDF (gemaakt met de opmaak van de kit, bijvoorbeeld in een Claude-gesprek) uitlezen zonder iets te
  schrijven. De server geeft de gelezen velden, de regels van de kit-tabel als de som klopt of anders de gevonden bedragen, een voorstel voor
  klant en kans, of het nummer of de PDF al bestaat, een voorstel om het als nieuwe versie van een bestaande import te zien. Ook zegt de server of de import
  meteen vanzelf mag.
- **Stand in v1:** aan (`sales.mjs:722-753`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:725`), omdat de PDF klantgegevens bevat (`sales.mjs:723`).
- **Schermen:** `offerteImportVenster` (`sales/schermen.js:406-573`): sleepvlak voor een of meer PDF's met eventueel de HTML-versie erbij; per
  PDF een kaart; knop Importeren op de lijst (`sales/schermen.js:347`).
- **Routes, functie of taak:** `POST /api/offertevoorbeeld` (`sales.mjs:724`); `leesPdf` met `offerte_lees.py` (`sales.mjs:469-485`).
- **Regels:**
  - de PDF als base64, beginnend met `JVBERi0`, hooguit 6 MB (`sales.mjs:487-492`);
  - de route staat in `ZONDER_BON`: er komt geen bon met het antwoord in `command_receipt` (`sales.mjs:722`, `server.mjs:1114-1116`);
  - `offerte_lees.py` draait met `python -I`, krijgt de PDF via stdin, schrijft geen bestanden en geeft bij een fout niets terug; de server
    maakt daar 422 "PDF niet te lezen" van, met een klok van 20 seconden (`offerte_lees.py:3-9`, `offerte_lees.py:199-206`,
    `sales.mjs:469-485`);
  - het script leest alleen de vaste delen van de kit op de tekst van de labels: kop, de kolommen onder FACTUUR AAN, rail, voet en
    metadata; zijn de bronnen van het nummer het niet eens, dan geen nummer (`offerte_lees.py:68-104`);
  - de kit-tabel telt alleen als de som van de rijen het totaal exclusief btw is en er hooguit twintig rijen zijn
    (`offerte_lees.py:144-163`); anders hooguit veertig gevonden bedragen met hun rij als context, plus of er iets is afgekapt
    (`offerte_lees.py:165-177`);
  - het aanbevolen bedrag wordt alleen voorgekozen bij precies één rij met het losse kenteken AANBEVOLEN of RECOMMENDED en één bedrag
    (`sales.mjs:536-542`);
  - het klantvoorstel en of het zeker is (zie OFF-26) (`sales.mjs:552-568`);
  - bestaat er al iets: dezelfde PDF (sha256 over alle PDF's en vaste versies), een nummer uit het portaal, hetzelfde nummer en label, of een
    nieuw label op een bestaande import (`sales.mjs:578-592`);
  - een voorstel voor een nieuwe versie: een import zonder akkoord van dezelfde klant met hetzelfde nummer behalve het volgnummer achteraan
    (`sales.mjs:191-195`, `sales.mjs:734-740`);
  - de kans alleen bij een zekere klant en als hij zelf zeker en nog vrij is; anders drie voorstellen (`sales.mjs:741-748`);
  - automatisch is waar als de klant zeker is, er geen fout is, niets ontbreekt (nummer, datum, geldig tot, titel) en er geen
    versievoorstel is (`sales.mjs:593`, `sales.mjs:750`).
- **Gegevens:** leest `offerte`, `offerte_versie`, `klant`, `deal`; schrijft niets.
- **Toets:** `toets-offerteimport.mjs:73` (de lezer), `toets-offerteimport.mjs:135` (voorbeeld schrijft niets).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertevoorbeeld'`, `leesPdf`, `pdfUit` | `sales.mjs:724`, `sales.mjs:469`, `sales.mjs:487` |
| `aanbevolenBedrag`, `bestaand`, `zelfdeReeks` | `sales.mjs:537`, `sales.mjs:578`, `sales.mjs:192` |
| `lees` (Python) | `offerte_lees.py:55` |
| `offerteImportVenster`, `voorstel` | `sales/schermen.js:406`, `sales/schermen.js:446` |
