# DEL-09 Een bericht wegleggen

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar legt een gedeeld bericht weg zonder ticket. Het staat daarna bij Afgehandeld met het label Weg.
- **Stand in v1:** aan; geen flag in de code (`deel/routes.mjs:125-132`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`deel/routes.mjs:126`).
- **Schermen:** Werk, `#gedeeld`, knop Weg bij elk open bericht dat niet wordt voorgesteld (`werk/scherm.js:957`, `werk/scherm.js:964`, `werk/scherm.js:985`); melding "Weggelegd".
- **Routes, functie of taak:** `POST /api/gedeeld/:id/weg` (`deel/routes.mjs:125-132`).
- **Regels:**
  - Alleen een open bericht (`wacht`, `bezig`, `klaar`, `fout`), anders 409 "dit bericht is al afgehandeld" (`deel/routes.mjs:77`, `deel/routes.mjs:128`). Een bericht met een ticket gaat niet weg (`deel/toets.mjs:168`).
  - De route staat ook `bezig` toe; de ronde schrijft daarna niets meer over het bericht heen (`deel/routes.mjs:68`, `deel/routes.mjs:72`, `deel/toets.mjs:139-143`). Het scherm toont bij `wacht` of `bezig` zonder `hangt` geen knop Weg (`werk/scherm.js:961`).
  - Audit `deel.weg` met alleen het id (`deel/routes.mjs:130`).
  - Het scherm vergeet de aanpassingen in het formulier (`werk/scherm.js:957`).
- **Gegevens:** schrijft `deelbericht` (status `weg`), `audit_event`.
- **Toets:** `deel/toets.mjs:139-144`, `deel/toets.mjs:168`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gedeeld/:id/weg'` | `deel/routes.mjs:125` |
| De knop Weg | `werk/scherm.js:957` |
