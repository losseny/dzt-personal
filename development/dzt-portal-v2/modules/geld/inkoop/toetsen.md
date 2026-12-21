# Inkoop: toetsen

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `inkoop/toets.mjs` | ja (`package.json:18`; los `npm run toets:inkoop`, `package.json:174`) | Zie de blokken hieronder |
| `portaal/toets.mjs` | ja (`package.json:18`) | De inkooproutes staan alleen in de lijst voor de eigenaar op het portaal (`portaal/toets.mjs:14`, `portaal/toets.mjs:31`) |
| `orders/toets.mjs` | ja (`package.json:18`) | De inkooproutes in de lijst van geldroutes (`orders/toets.mjs:332`) |
| `regels/toets.mjs` | ja (`package.json:18`) | De regel `inkoop_verval` (module `regels-en-ketens`, `regels/toets.mjs:61`) |
| `sales/toets.mjs` | ja (`package.json:18`) | De hash `#inkoop` in de schil van Sales (`sales/toets.mjs:103`) |

## De blokken van `inkoop/toets.mjs`

| Regels | Blok | Wat |
|---|---|---|
| 8-21 | keuring (puur) | `inkoopReden`: elke reden (INK-01) |
| 23-59 | batch (puur) | IBAN-controle, `klaarReden`, verrekenen van creditnota's, splitsen, pain.001 als geldige XML (INK-11, INK-13) |
| 64-115 | PDF-regels (puur) | `leesFactuur` op nagebootste teksten met nep-IBAN's en nep-nummers (INK-05) |
| 117-254 | tegen het toetscluster | De haak, schaduw onzichtbaar, geen tweede rij, terugvullen droog en echt, rechten 404, `row_version` 409, Ongedaan, bijlage, uit (INK-01, INK-07, INK-12, INK-20, INK-21) |
| 256-307 | labelronde | Label aan en weg, overnemen van een rij uit de weging, vangnet, melding label nog aan, Nu verversen (INK-02, INK-03, INK-04) |
| 308-367 | betaalgegevens en batch | Aanvullen, IBAN bevestigen, afwijkend, dubbel, eigen IBAN uit de bedrijfsgegevens, batch met datum, al in een betaalbestand, `opnieuw`, audit met alleen ids (INK-09, INK-10, INK-11, INK-13, INK-14) |
| 368-391 | PDF in de ronde en op de knop | Alleen lege velden, status blijft; 409 zonder Gmail, 404 voor een collega (INK-05, INK-06) |
| 392-515 | naar Exact en project kiezen | De relay, plannen, één keer, Ongedaan, Doorgestuurd, schakelaar, project kiezen, het vak op de projectpagina, labels verplaatsen heen en terug (INK-15 tot INK-19) |
| 517-568 | verkoop naar Exact | Verstuurd vanaf 27 november 2026, één keer, betaald zetten, Harvest zonder PDF (INK-22) |

Bron: de kopregels van de blokken (`inkoop/toets.mjs:8`, `:23`, `:64`, `:117`, `:256`, `:308`, `:368`, `:392`, `:517`) en de
regels die op de routes zoeken; niet elke bewering is nagelezen.

## Wat de toetsen niet dekken, voor zover te zien

- Het scherm Inkoop (`sales/schermen.js:1564-1826`): geen toets gevonden voor de meldingen, het IBAN-blok, de filters of de selectie.
- Het adrescommando in `inkoop/exact.mjs:231-256`: geen toets gevonden.
- `scripts/inkoop.mjs`: geen toets gevonden; `terugvullen` zelf wel.
- De echte Gmail en de echte relay: de toets gebruikt nepkoppelingen (`inkoop/toets.mjs:403`, `inkoop/toets.mjs:399`).
- Een lijst van meer dan 500 rijen (de grens van `leesRijen`): geen toets gevonden.
