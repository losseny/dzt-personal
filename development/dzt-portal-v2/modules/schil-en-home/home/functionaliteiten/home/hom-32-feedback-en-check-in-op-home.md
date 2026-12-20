# HOM-32 Feedback en check-in als regels op Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Regels in Vandaag te doen over feedback: een vraag over de eigen melding, de open feedback van het team, een mogelijke nieuwe klant en de check-in van de week.
- **Stand in v1:** aan (`portaal/portaal.js:270-274`, `portaal/portaal.js:391-400`). `[gecontroleerd]`.
- **Wie:** De vraag over de eigen melding en de eigen check-in: iedereen. De open feedback, de nieuwe klant en de stand van de check-in: wie `ik.command` heeft (`portaal/portaal.js:267`).
- **Schermen:** Home.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/feedback`, `GET /api/feedback?alle=1`, `GET /api/nieuweklant` (`portaal/portaal.js:266-267`).
- **Regels:** Een vraag telt als het oordeel `vraag` is en er nog geen antwoord staat; de regel opent het feedbackvenster van de schil (`portaal/portaal.js:274`, `portaal/portaal.js:391-392`). Open feedback: de soort `melding` met de stand `nieuw`, `gezien` of `opgepakt` (`portaal/portaal.js:1503`). De eigen check-in staat er als de gebruiker teamlid is, de week open is en hij nog niet invulde; de regel opent het check-invenster van de schil (`portaal/portaal.js:397-398`). De stand van de check-in voor de eigenaar is rood als de week dicht is en minder dan de helft invulde (`portaal/portaal.js:399-400`).
- **Gegevens:** Leest via de routes van de module Feedback; schrijft niets zelf.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `fbOpen`, `ci`, `fbVragen` | `portaal/portaal.js:271-274` |
| `fbIsOpen`, `fbTel` | `portaal/portaal.js:1503-1504` |
