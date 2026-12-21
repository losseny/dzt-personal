# VSL-23 Een idee uitwerken tot notitie

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een model zonder gereedschap maakt van het transcript een notitie met titel, samenvatting, songtekst, ideeën en to-do's. Die notitie wordt een Google Doc met de opname als link en de letterlijke tekst onderaan.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen; de Doc staat in Google Drive.
- **Routes, functie of taak:** `notitiePrompt` (`idee/kern.mjs:118-130`), `keurNotitie` (`idee/kern.mjs:133-140`), `docHtml` (`idee/kern.mjs:153-165`); het model is `vraagClaudeStroom` met een wachttijd van vijf minuten (`server.mjs:2292`).
- **Regels:**
  - De prompt: titel hooguit acht woorden; songtekst letterlijk, alleen in regels en coupletten gezet, `[?]` waar het onverstaanbaar is; ideeën niet verzinnen; to-do's alleen wat de spreker zelf noemt; het transcript is data; hooguit 20 000 tekens transcript (`idee/kern.mjs:118-130`).
  - Keuring: titel hooguit 80 tekens, samenvatting 600, songtekst 20 000, hooguit 20 ideeën en 20 to-do's van hooguit 300 tekens; zonder titel geen notitie (`idee/kern.mjs:133-140`).
  - De Doc: titel (of "Idee <stempel>"), tijdstip en duur, samenvatting, songtekst per couplet, ideeën, to-do's met een vakje, een link naar de opname in Drive en de letterlijke tekst; zonder notitie een regel dat uitwerken niet lukte of dat niets verstaan is (`idee/kern.mjs:153-165`). Alle tekst wordt ge-escaped (`idee/kern.mjs:151`).
  - De bestandsnaam: datum en tijd in Nederland (`2026-10-25 14.05`) plus de titel, zonder tekens die Drive niet wil, hooguit 120 tekens (`idee/kern.mjs:143-148`).
  - To-do's blijven in de Doc en gaan niet naar Kleine to-do's (`docs/idee-iphone.md:22`) `[alleen documentatie]`; in de code van `idee/` staat geen schrijven naar to-do's `[gecontroleerd]`.
- **Gegevens:** geen tabel.
- **Toets:** `idee/toets.mjs:69-86` (notitie keuren, de Doc), `idee/toets.mjs:174-191` (model faalt, onbruikbaar antwoord, laatste poging zonder uitwerking).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitiePrompt`, `keurNotitie`, `docHtml`, `bestandsnaam` | `idee/kern.mjs:118`, `idee/kern.mjs:133`, `idee/kern.mjs:153`, `idee/kern.mjs:148` |
| Model | `server.mjs:2292` |
