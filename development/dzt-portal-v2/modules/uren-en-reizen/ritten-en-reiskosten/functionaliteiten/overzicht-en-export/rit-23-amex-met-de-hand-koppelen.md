# RIT-23 Amex met de hand koppelen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet in het overzicht de Amex-afschrijvingen van de maand zonder rit of bon en koppelt er met één klik een rit of bon met hetzelfde bedrag aan.
- **Stand in v1:** aan; geen flag (`ritten.mjs:421-435`).
- **Wie:** alleen de eigenaar (`ritten.mjs:169`, `ritten.mjs:423`).
- **Schermen:** Ritten en bonnen, het blok Amex: per afschrijving knoppen "Hoort bij rit/bon …" (`ritten/schermen.js:233-240`, `ritten/schermen.js:253-258`). Op het portaal staat de route in de lijst die alleen de eigenaar mag (`server.mjs:303`).
- **Routes, functie of taak:** `POST /api/amexkoppel` (`ritten.mjs:422`); de lijsten `zonder_koppeling` en `open` uit `GET /api/rittenoverzicht` (`ritten.mjs:298-307`, RIT-14).
- **Regels:**
  - `amex_id`, `soort` (`rit` of `bon`) en `id` (`ritten.mjs:424`).
  - De afschrijving bestaat en hangt nergens aan, anders 409 (`ritten.mjs:425-426`).
  - De rit of bon is betaald met `amex` en nog niet gekoppeld, anders 409 (`ritten.mjs:428-429`).
  - Het bedrag moet gelijk zijn, anders 409 (`ritten.mjs:430`).
  - Daarna deelt `deelIn` de AMEX-regels opnieuw in (`ritten.mjs:432`; module Bank en AMEX).
  - Audit `amex.gekoppeld` (`ritten.mjs:433`).
  - Het scherm toont als kandidaat alleen ritten en bonnen met hetzelfde bedrag binnen hetzelfde venster als het vanzelf koppelen (`ritten/schermen.js:233-235`).
- **Gegevens:** leest `amex_transactie`; schrijft `rit.amex_id`, `declaratie.amex_id`.
- **Toets:** `toets.mjs:2175-2183`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexkoppel'`, `kandidaten`, `koppel` | `ritten.mjs:422`, `ritten/schermen.js:235`, `ritten/schermen.js:236` |
