# RIT-15 Een rit corrigeren na goedkeuring

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beoordelaar past vervoer, betaalwijze, km of bedrag van andermans rit aan in een goedgekeurde week, met een reden. De stand voor en na komt in het logboek.
- **Stand in v1:** aan; geen flag (`ritten.mjs:235-245`).
- **Wie:** `uur.goedkeuren`, nooit de eigen rit (`hulp.mjs:76`, `hulp.mjs:81`).
- **Schermen:** Ritten en bonnen, de knop Corrigeer en het venster Rit corrigeren (`ritten/schermen.js:134`, `ritten/schermen.js:176-203`).
- **Routes, functie of taak:** `POST /api/ritten/:id/correctie` (`ritten.mjs:235`); de controle `corrigeerbaar` (`hulp.mjs:74-87`).
- **Regels:**
  - Een reden van 3 tot en met 300 tekens (`hulp.mjs:77`).
  - De week van de rit is goedgekeurd; anders 409 (`hulp.mjs:82-83`).
  - Niet geëxporteerd voor salaris en niet op een factuurregel die niet vrij is (`hulp.mjs:84-85`).
  - De keuring is die van RIT-02 op de bestaande rij plus de wijziging; datum en agendapunt blijven (`ritten.mjs:237`).
  - Een oude rit met eigen auto en een bedrag mag dat bedrag houden als betaalwijze en bedrag niet veranderen (`ritten.mjs:32-34`).
  - Amex-koppeling en parkeerbonnen zoals bij RIT-03 (`ritten.mjs:239-241`).
  - Audit `rit.gecorrigeerd` met reden en voor en na van vervoer, betaald, km en bedrag (`ritten.mjs:242-243`).
- **Gegevens:** schrijft `rit`, `declaratie` (`rit_id` los); leest `uur_week`, `factuur_regel`, `amex_transactie`.
- **Toets:** `toets.mjs:2200`, `toets.mjs:2214` (beoordelaar, reden, niet eigen, niet geëxporteerd of gefactureerd; oude rit eigen auto).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/ritten/:id/correctie'`, `corrigeerbaar`, `correctieRitBon` | `ritten.mjs:235`, `hulp.mjs:74`, `ritten/schermen.js:176` |
