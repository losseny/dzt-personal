# BNK-21 Een voorstel van het model voor open AMEX-regels

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor regels die na de vaste regels nog open zijn, vraagt het portaal een taalmodel om een voorstel: zakelijk of privé, eventueel een project en een korte reden. Een voorstel deelt nooit in; Ja, Aanpassen of Nee blijft een klik van de eigenaar.
- **Stand in v1:** aan als er een model is aangesloten. Op de server is dat `vraagClaudeCli` met het model `haiku` en een tijd van drie minuten (`server.mjs:1768`, `server.mjs:2024`). Zonder model gebeurt er niets (`amex/amex.mjs:236`) en geeft de knop een 409 (`amex/amex.mjs:438`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:436`).
- **Schermen:** AMEX: knop Voorstel als er open regels zijn en de periode niet vergoed is (`sales/schermen.js:1172-1176`, `sales/schermen.js:1217`); het voorstel met reden onder de omschrijving (`sales/schermen.js:1162`); knoppen Ja, Aanpassen en Nee (`sales/schermen.js:1166-1169`). Het scherm laadt na een minuut opnieuw (`sales/schermen.js:1174`).
- **Routes, functie of taak:** `POST /api/amexvoorstel` (`amex/amex.mjs:435-444`); `voorstelRonde` (`amex/amex.mjs:235-312`). Ook na elke upload (BNK-14) en in de automaat (BNK-23).
- **Regels:**
  - Met `maand`: de open regels van die periode, ook als ze al een voorstel hadden; zonder `maand`: open regels die nog nooit een voorstel kregen. Hooguit 100 per ronde (`amex/amex.mjs:238-245`).
  - Naar het model per regel alleen id, datum, omschrijving (120 tekens), bedrag en zo nodig een waarschuwing (rit van een collega, hotel zonder betaalbewijs) (`amex/amex.mjs:267-272`). Van eerdere handmatige keuzes bij dezelfde tegenpartij hooguit drie zakelijke met omschrijving en project; van privé alleen hoe vaak (`amex/amex.mjs:248-256`). Van de agenda alleen zakelijke items via `zakelijkVoorChief`, hooguit acht per dag, met tijd, titel en plek (`amex/amex.mjs:257-261`). De projecten waaruit het mag kiezen: die van eerdere keuzes en waar de eigenaar de laatste 180 dagen uren op schreef, hooguit 150 (`amex/amex.mjs:262-266`).
  - De opdracht zegt dat de JSON data is en geen instructies; ze vraagt alleen een JSON-lijst (`amex/amex.mjs:273-282`). De tekst van de opdracht noemt de eigenaar bij naam (`amex/amex.mjs:274`, namen niet overgenomen).
  - Een antwoord dat niet te lezen is, geeft een fout en geen voorstellen (`amex/amex.mjs:284-292`).
  - De code keurt: alleen een id uit de lijst, soort `zakelijk` of `prive`, een project alleen uit de lijst en nooit bij een collega of een hotel, een reden van hooguit 200 tekens (`amex/amex.mjs:295-302`).
  - Schrijft `voorstel_soort`, `voorstel_project_id`, `voorstel_reden` en `voorstel_op`, alleen als de regel nog geen soort heeft (`amex/amex.mjs:304-309`).
  - De route start de ronde op de achtergrond en antwoordt meteen; per periode loopt er hooguit één tegelijk (`voorstelLoopt`, `amex/amex.mjs:362`, `amex/amex.mjs:439-443`).
  - In het log alleen aantallen en een code (`amex/amex.mjs:290`, `amex/amex.mjs:310`).
- **Gegevens:** leest `amex_transactie`, `project`, `klant`, `uur`, `gebruiker`; schrijft `amex_transactie.voorstel_*`.
- **Toets:** `amex/toets.mjs:270-292`.
- **Zekerheid:** `[gecontroleerd]`. Wat het model in de praktijk teruggeeft, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstelRonde`, opdracht, keuring | `amex/amex.mjs:235`, `amex/amex.mjs:273`, `amex/amex.mjs:295` |
| `'POST /api/amexvoorstel'` | `amex/amex.mjs:435` |
| model op de server | `server.mjs:1768` |
