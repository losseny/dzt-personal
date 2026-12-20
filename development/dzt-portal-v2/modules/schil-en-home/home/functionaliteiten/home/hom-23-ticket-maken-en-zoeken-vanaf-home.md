# HOM-23 Snel een ticket maken en zoeken vanaf Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een knop + Ticket die het ticketvenster van de schil opent. In de nieuwe Home staat ook een zoekknop die het zoekvenster van de schil opent.
- **Stand in v1:** aan (`portaal/portaal.js:477-480`, `portaal/portaal.js:787-789`). `[gecontroleerd]`.
- **Wie:** + Ticket: wie `werk.gebruiken` heeft en voor wie Mijn werk laadde (`portaal/portaal.js:479`). Zoeken: in de nieuwe Home, dus alleen de eigenaar (`portaal/portaal.js:475`, `portaal/portaal.js:481`).
- **Schermen:** Home.
- **Routes, functie of taak:** Geen eigen route; roept `window.dztTicket` en `window.dztZoek` aan (`dzt-schil.js:515`, `dzt-schil.js:1279`).
- **Regels:** Het commentaar zegt dat de server het recht opnieuw keurt (`portaal/portaal.js:478`).
- **Gegevens:** Geen; het venster hoort bij de module Schil.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; de vensters zelf zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketKnop`, `wissel` | `portaal/portaal.js:479-480` |
| De zoekknop | `portaal/portaal.js:788` |
