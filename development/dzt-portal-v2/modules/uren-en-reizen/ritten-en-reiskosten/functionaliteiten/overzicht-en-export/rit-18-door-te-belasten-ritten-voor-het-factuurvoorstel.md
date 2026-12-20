# RIT-18 Door te belasten ritten voor het factuurvoorstel

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een functie die de ritten geeft die naar de klant kunnen: goedgekeurd, met km per auto, op een factureerbaar project. De module Facturen maakt er de regel Reiskosten van.
- **Stand in v1:** aan; geen flag (`ritten.mjs:56-67`).
- **Wie:** geen eigen recht; wie het factuurvoorstel opent (module Facturen).
- **Schermen:** geen eigen scherm; het factuurvoorstel van de module Facturen. De kaart Doorbelasten aan de klant legt het uit (`app.js:2012`).
- **Routes, functie of taak:** `openRitten(c, { projectId, tot })` (`ritten.mjs:60`); aangeroepen in `facturen.mjs:16` (import). `kmBedrag` wordt daar ook gebruikt.
- **Regels:**
  - Km ingevuld, vervoer `eigen_auto`, `zaak_auto` of `huurauto` (`ritten.mjs:63`).
  - Project factureerbaar met facturatiemodel `nacalculatie` of `care` (`ritten.mjs:63`).
  - Een project met een reisbudget nooit: die rit gaat van het budget af (`ritten.mjs:64`).
  - De week van de rit is goedgekeurd (`ritten.mjs:53`, `ritten.mjs:65`).
  - Op of voor de datum `tot`, eventueel één project (`ritten.mjs:65`).
  - Nog niet op een factuurregel die niet vrij is (`ritten.mjs:66`); de database laat een rit op hooguit één niet-vrije regel staan (`migraties/017-ritten-export-factuur-amex.sql:36`).
  - `prijs_cent` is het doorbelastingstarief van die dag of leeg (`ritten.mjs:58`, `ritten.mjs:61`).
- **Gegevens:** leest `rit`, `project`, `klant`, `gebruiker`, `uur_week`, `rit_doorbelasting`, `factuur_regel`.
- **Toets:** `toets.mjs:2114-2128` (in het voorstel, gereserveerd, vrij na annuleren); `reiskosten-toets.mjs:133` (met een reisbudget nooit apart, voor bonnen).
- **Zekerheid:** `[gecontroleerd]` voor deze functie; wat `facturen.mjs` ermee doet is niet gelezen (module Facturen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openRitten`, `GOEDGEKEURD`, `DOORBELAST_OP` | `ritten.mjs:60`, `ritten.mjs:53`, `ritten.mjs:54` |
