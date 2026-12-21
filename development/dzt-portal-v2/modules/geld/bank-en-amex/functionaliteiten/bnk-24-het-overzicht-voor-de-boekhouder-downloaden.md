# BNK-24 Het overzicht voor de boekhouder downloaden

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per afschriftperiode een overzicht voor de boekhouder: alleen de zakelijke regels met categorie, klant, project, land, btw-soort en indicatief btw-bedrag; van privé alleen één totaal. Standaard als Excel, op verzoek als CSV.
- **Stand in v1:** aan (`amex/amex.mjs:455-462`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:456`).
- **Schermen:** AMEX, knop Overzicht (Excel), alleen als alles is ingedeeld of de periode vergoed is (`sales/schermen.js:1205`, `sales/schermen.js:1222-1223`, `sales/schermen.js:1227`).
- **Routes, functie of taak:** `GET /api/amexoverzicht?maand=&vorm=csv` (`amex/amex.mjs:455`); `overzichtXlsx` (`amex/amex.mjs:93`), `overzichtCsv` (`amex/amex.mjs:81`), `xlsx` (`amex/xlsx.mjs:34`).
- **Regels:**
  - Geen regels in de periode is 404; een regel nog in te delen is 409 (`amex/amex.mjs:458-459`).
  - Excel: kop, per zakelijke regel datum (dd-mm-jjjj), omschrijving, bedrag, categorie, klant, project, land, btw-soort en btw indicatief; onderaan zakelijk, privé en totaal kaart (`amex/amex.mjs:93-101`). De tekst van de regel zakelijk noemt de eigenaar bij naam (`amex/amex.mjs:99`, namen niet overgenomen).
  - CSV: puntkomma's, BOM, CRLF; een cel die met `=`, `+`, `-` of `@` begint, krijgt een apostrof ervoor, behalve een negatief bedrag (`amex/amex.mjs:70-87`). De CSV heeft geen kolom klant (`amex/amex.mjs:83`).
  - `xlsx`: één werkblad, een zip zonder compressie, tekst als `inlineStr` zodat een cel nooit een formule wordt, euro-opmaak en vet (`amex/xlsx.mjs:1-5`, `amex/xlsx.mjs:34-54`). Een getal dat niet eindig is, wordt een lege cel (`amex/xlsx.mjs:38`).
  - Bestandsnaam `AMEX_<maand>_zakelijk.xlsx` of `.csv` (`amex/amex.mjs:460-461`).
- **Gegevens:** leest via `regelsVan` (BNK-17).
- **Toets:** `amex/toets.mjs:9-24`, `amex/toets.mjs:69-70`, `amex/toets.mjs:139`, `amex/toets.mjs:176-177`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/amexoverzicht'` | `amex/amex.mjs:455` |
| `overzichtCsv`, `overzichtXlsx`, `cel`, `btwCent` | `amex/amex.mjs:81`, `amex/amex.mjs:93`, `amex/amex.mjs:72`, `amex/amex.mjs:51` |
| `xlsx`, `zip` | `amex/xlsx.mjs:34`, `amex/xlsx.mjs:11` |
