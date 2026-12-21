# Bank en AMEX: toetsen

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `amex/toets.mjs` | ja (`package.json:18`; ook `toets:amex`, `package.json:175`) | Puur: btw-bedrag, totalen, CSV-overzicht, perioden, collega (regels 9-36). PDF-afschrift en Excel; nep-Drive voor `zetInMap` (38-92). Tegen het toetscluster: alleen de eigenaar (finance en admin 404), indelen met regels, half overzicht geweigerd, eigen rekening, betaalbestand, vergoeding en vast na vergoed, begindag, PDF twee keer (94-222). Analyse na de upload: eerdere keuze, agenda, betaalbewijs, collega, voorstel en Nee (223-297). De mail: verzendmoment, wacht, schaduw, vanaf, één keer per periode, mislukt en onbekend (298-324) |
| `toets.mjs` | ja (`package.json:18`) | Blok bankafschrift: CAMT.053, saldocontrole, AMEX-afrekening, `GET /api/geld`, koppelen, toch niet betaald, categorieën indelen en vanzelf toepassen (`toets.mjs:750-814`). AMEX-CSV inlezen en dubbel inlezen (`toets.mjs:2130-2142`). Geldfixes: posten zonder referentie, volledig gecrediteerd (`toets.mjs:2889-2952`). Geld alleen voor de eigenaar (`toets.mjs:546`) |
| `financien/toets.mjs` | ja (`package.json:18`) | Het ABN-tekstbestand (`financien/toets.mjs:50`) |
| `portaal/toets.mjs` | ja (`package.json:18`) | De bankroutes staan in de lijst van routes die op het portaal dicht zijn voor anderen dan de eigenaar (`portaal/toets.mjs:32`) |
| `orders/toets.mjs` | ja (`package.json:18`) | Idem voor de bankroutes (`orders/toets.mjs:333`) |

Van de toetsbestanden zijn alleen de koppen van de blokken en de genoemde regels gelezen.

## Wat de toetsen niet dekken, voor zover te zien

- `GET /api/banktransacties` (BNK-06): geen toets gevonden.
- De twee achtergrondtaken als taak (`server.mjs:2020`, `server.mjs:2028`); de functies erachter wel.
- `POST /api/amexvoorstel` met een model (alleen zonder model: `amex/toets.mjs:292`).
- De schermen Geld, Analyse en AMEX in `sales/schermen.js`.
- `pdfWoorden` met een echte PDF en Python; de toets geeft woorden als vaste invoer (`amex/toets.mjs:38-64`).
- Een echte export van ABN AMRO (commentaar `bank.mjs:245`).
