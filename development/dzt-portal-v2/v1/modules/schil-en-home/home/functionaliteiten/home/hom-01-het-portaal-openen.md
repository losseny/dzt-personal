# HOM-01 Het portaal openen: de pagina, de router en de tabbalk

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Op het adres van het portaal geeft `/` de pagina van Home. Het script leest wie je bent en toont op de hash het juiste scherm: Home zonder hash, anders Profiel, Team, Wie is waar, Feedback, Strategie, Concepten, Notities, Voorbereiden, HR, Offertes, Kansen, een sectie, Instellingen, Werknemers of Care-klant maken.
- **Stand in v1:** aan; geen flag in de code van de router (`portaal/portaal.js:2758-2827`). `[gecontroleerd]`.
- **Wie:** Iedereen die op het portaal binnenkomt. In het menu staat Home voor elke rol behalve partner, marketing en klant (`dzt-schil.js:662`, `dzt-schil.js:664`). Schermen met `ik.command` in de voorwaarde opent de router alleen voor het account van de eigenaar (`portaal/portaal.js:2789-2802`, `server.mjs:669`).
- **Schermen:** `/` op `portal.dztechnologies.dev` (`server.mjs:1586`); `/portaal` op elk adres waar het statische pad bestaat (`server.mjs:1194`). De pagina: `portaal/portaal.html:670-682`.
- **Routes, functie of taak:** Geen eigen route. Statische paden `/portaal`, `/portaal.js`, `/portaal-sw.js`, `/portaal.webmanifest` (`server.mjs:1194-1195`). Leest `GET /api/ik` (`portaal/portaal.js:2761`). Functie: de router (`portaal/portaal.js:2758-2827`).
- **Regels:** Op het portaaladres bestaat alleen wat in `portaalMag` staat, plus de lijst voor de eigenaar; de rest geeft 404 (`server.mjs:276`, `server.mjs:309`, `server.mjs:1404`, `server.mjs:1550`). Lukt `GET /api/ik` niet: bij 403 of 404 de tekst dat het portaal niet aan staat voor dit account, bij geen verbinding de tekst dat Home nog niet op het toestel staat, anders een knop Opnieuw (`portaal/portaal.js:2761-2766`). De tabbalk op de telefoon toont Home, Uren, Service, Learning en Menu; tabs die de rol of de rechten niet toelaten gaan weg (`portaal/portaal.js:51-52`, `portaal/portaal.js:2771-2772`). Alleen de laatste routewissel mag tekenen (`portaal/portaal.js:2773-2777`). `#feedback` zonder `ik.command` toont Home en opent het feedbackvenster van de schil (`portaal/portaal.js:2780-2781`, `portaal/portaal.js:2803`). `#chat` stuurt door naar `/werk#chat` (`portaal/portaal.js:2788`). Een onbekende hash valt terug op Home (`portaal/portaal.js:2803`). Een fout bij laden: bij 403 of 404 de tekst dat dit deel er niet is voor het account, anders Opnieuw (`portaal/portaal.js:2804-2809`). Na een routewissel gaat het scherm naar boven en de focus naar de inhoud (`portaal/portaal.js:2810-2814`). De skiplink verzet alleen de focus (`portaal/portaal.js:2817`).
- **Gegevens:** Leest via `GET /api/ik`; schrijft niets.
- **Toets:** `portaal/toets.mjs:1` (wat op het portaaladres bestaat); `portaal/toets.mjs:606` (wie van Command naar welke portaalplek gaat). De router zelf in een browser: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; `portaalMag`, `portaalEigenaarMag` en het slot zijn alleen op de genoemde regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De router, `toon` | `portaal/portaal.js:2758`, `portaal/portaal.js:2774` |
| `magTab`, de tabbalk | `portaal/portaal.js:2771`, `portaal/portaal.js:51` |
| `PORTAAL`, `PORTAAL_PAD`, `PORTAAL_SCHIL`, `portaalMag` | `server.mjs:266-268`, `server.mjs:276` |
| `/` wordt `/portaal` | `server.mjs:1586` |
| De pagina | `portaal/portaal.html:670` |
