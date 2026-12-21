# Command: regels en grenzen

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Het scherm toont, de server beslist.** `app.js` vraagt en toont; elke regel over rechten, bedragen of uren ligt op de server
  (`app.js:2`). `jedag.js` (module vandaag-en-dag sinds 21 december 2026) is puur: geen model, alleen bestaande bronnen; een bron die ontbreekt laat zijn regel weg (`jedag.js:176-183`).
- **Geen HTML uit data.** Alles via `h()`; `innerHTML` alleen voor vaste SVG's (`app.js:1`, `app.js:53`, `app.js:59`, `app.js:7261`,
  `app.js:7277`).
- **Idempotentie.** Elke `POST` krijgt een `idempotency-key` (behalve `/api/fit`); de wachtrij verstuurt opnieuw met dezelfde sleutel
  (`app.js:172`, `app.js:6380`).
- **Privacy op een gedeeld toestel.** `/api/ik` komt in een gewone browser nooit uit de kopie; bij een 401 of omleiding nooit
  (`app.js:181-183`, `app.js:191-194`, `app.js:5159-5161`). Een kopie hoort bij één gebruiker (`dzt-uren-<id>`); tot zeker is wie
  er kijkt, gaat er niets in de database van de vorige (`app.js:5132-5137`, `app.js:6374`). Bij uitloggen gaat de kopie mee
  (`app.js:303-315`).
- **Privé blijft van het toestel.** Reis, reisbijlage, `/api/dag`, `/api/moment` en `/api/dagtitels` komen nooit in de kopie
  (`app.js:5089-5090`, `app.js:6975-6977`). Een reismail gaat nooit naar het conceptmodel en krijgt nooit Naar (`jedag.js:117-122`).
  Voorlezen van privé alleen met de stem van het toestel (`jedag.js:181`). Een positie wordt nergens bewaard (`app.js:7014-7020`).
- **Nooit vanzelf iets versturen.** Concept klaarzetten zet een concept in Gmail; versturen doet de gebruiker (`app.js:7442-7443`,
  `app.js:7457`). Pushknoppen openen alleen, ze veranderen niets (`sw.js:95`). De hulptekst: "Het verstuurt nooit uit zichzelf."
  (`app.js:599`).
- **Ongedaan.** Een veeg wacht 5 s met Ongedaan (`app.js:7471-7477`); Later en Herinner me hebben Ongedaan (`app.js:7426-7429`).
- **Wachtrij.** Alleen de patronen in `WACHTBAAR`; al het andere offline geeft een melding (`app.js:5170`). Na vijf mislukte pogingen
  of een weigering naar Niet verwerkt; nooit stil weg (`app.js:6384-6387`).
- **Eén bron per pagina in de servicewerker.** Nooit een oude `index.html` met een nieuwe `app.js` of andersom (`sw.js:4-7`).
- **Doorsturen naar het portaal pas met een lege wachtrij** (`app.js:126-127`, `app.js:138`; het oude adres `app.js:6429-6430`).
- **Audit.** De pagina schrijft geen audit; wat de routes vastleggen, hoort bij hun module.
