# RIT-21 Amex inlezen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar leest de afschrijvingen van de Amex-kaart in, als CSV-export of als maandafschrift in PDF. Daarna koppelt het portaal ritten en bonnen (RIT-22), past het de regels van Geld en AMEX toe en start het op de achtergrond een voorstel voor wat open blijft.
- **Stand in v1:** aan; geen flag (`ritten.mjs:384-419`). Het voorstel op de achtergrond loopt alleen als er een model is meegegeven (`ritten.mjs:414`, `server.mjs:946`).
- **Wie:** alleen de eigenaar: niet het agent-account, met `cc.eigenaar` en het e-mailadres van de eigenaar (`ritten.mjs:168-169`, `ritten.mjs:385`).
- **Schermen:** Ritten en bonnen, het blok Amex met een bestandskeuze (`ritten/schermen.js:231-252`); niet op het oude urenadres (`urenapp/urenapp.js:1628`). Ook het blok AMEX op Geld gebruikt deze route (`sales/schermen.js:1182`; module Bank en AMEX).
- **Routes, functie of taak:** `POST /api/amexinvoer` (`ritten.mjs:384`); de CSV-lezer `leesAmex` en `csvRijen` (`ritten.mjs:71-122`); de PDF-lezer uit `amex/pdf.mjs` (`ritten.mjs:14`, `ritten.mjs:390`).
- **Regels:**
  - Een CSV of een PDF (base64) en een bestandsnaam tot 200 tekens (`ritten.mjs:386`); de server neemt een verzoek tot 4.200.000 bytes aan (`server.mjs:1621`).
  - CSV: scheidingsteken `;` of `,` naar wat in de eerste regel het meest voorkomt; aanhalingstekens; lege regels vallen weg (`ritten.mjs:71-85`).
  - CSV: de kopregel is de eerste met een kolom Datum, Date of Transactiedatum; Datum, Omschrijving en Bedrag zijn nodig; kolommen op naam in het Nederlands of Engels (`ritten.mjs:86-87`, `ritten.mjs:106-110`).
  - CSV: datum als JJJJ-MM-DD of dd/mm/jjjj; bedrag met euroteken of EUR, minteken of haakjes, komma of punt; een onleesbare regel weigert de hele upload met het regelnummer (`ritten.mjs:88-102`, `ritten.mjs:114`).
  - Elke regel krijgt een sleutel: sha256 van de regel plus een volgnummer bij gelijke regels in één bestand; een bestaande sleutel wordt overgeslagen (`ritten.mjs:117-119`, `ritten.mjs:403-404`).
  - PDF: een regel die er al staat met dezelfde dag, hetzelfde bedrag en dezelfde eerste acht tekens van de omschrijving (zonder spaties, hoofdletters gelijk) komt er niet nog eens bij, ook niet als hij uit een CSV kwam (`ritten.mjs:387-388`, `ritten.mjs:394-402`).
  - Hooguit 20000 regels (`ritten.mjs:391`).
  - Daarna: koppelen (`ritten.mjs:407`), `pasRegelsToe` uit `bank.mjs` (`ritten.mjs:408`), `deelIn` uit `amex/amex.mjs` met de agenda; een fout bij de agenda laat de upload heel (`ritten.mjs:409-410`).
  - Audit `amex.import` met regels, nieuw en gekoppeld (`ritten.mjs:411`).
  - Het voorstel wacht tot de import zichtbaar is, hooguit 60 keer 500 ms; een fout laat de upload heel (`ritten.mjs:412-417`).
- **Gegevens:** schrijft `amex_import`, `amex_transactie`; via RIT-22 `rit`, `declaratie`; via `bank.mjs` en `amex/amex.mjs` de tabellen van die modules.
- **Toets:** `toets.mjs:2130-2142` (403 voor anderen, geen kopregel, dubbel inlezen geeft niets nieuws, ook finance niet); de PDF: geen toets in deze module gezien (de toets van AMEX staat in `amex/toets.mjs`, module Bank en AMEX).
- **Zekerheid:** `[gecontroleerd]` voor deze route; `leesAfschrift`, `pdfWoorden`, `deelIn`, `voorstelRonde` en `pasRegelsToe` zijn niet gelezen (andere modules).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexinvoer'`, `leesAmex`, `csvRijen`, `amexDatum`, `amexBedrag`, `amexMag`, `amexKaart` | `ritten.mjs:384`, `ritten.mjs:104`, `ritten.mjs:71`, `ritten.mjs:88`, `ritten.mjs:94`, `ritten.mjs:169`, `ritten/schermen.js:231` |
