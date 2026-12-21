# BEV-16 Open updates voor het tabblad Security van My DZT

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de module levert per klant de lijst van open beveiligingsupdates voor het tabblad Security in My DZT: de titel, of hij misbruikt wordt, de link naar de openbare melding, de uiterste datum, de namen van de apparaten en of de klant een contract heeft.
- **Stand in v1:** schaduw: de functie geeft een lege lijst zolang de bot niet in de stand `aan` staat (`beveiliging/melding.mjs:161`).
- **Wie:** wie My DZT voor die klant mag lezen (module Klantportaal).
- **Schermen:** het tabblad Security in My DZT (module Klantportaal, `klantportaal/scherm.js:411-420`); het tabblad telt mee als er minstens één open update is (`klantportaal/scherm.js:71`).
- **Routes, functie of taak:** geen eigen route; de functie `voorKlant` (`beveiliging/melding.mjs:160-170`) wordt aangeroepen in `GET /api/mijn` van de module Klantportaal en komt in het antwoord als `beveiliging` (`klantportaal/routes.mjs:28`, `klantportaal/routes.mjs:384-385`).
- **Regels:**
  - Alleen treffers van die ene klant met de stand `nieuw`, `ticket` of `offerte` (`beveiliging/melding.mjs:164`).
  - Een treffer met een ticket dat klaar, geannuleerd of dubbel is, valt weg (`beveiliging/melding.mjs:164`).
  - Misbruikt eerst, daarna op de datum van maken (`beveiliging/melding.mjs:165`).
  - Van een apparaat gaat alleen de naam mee (`beveiliging/melding.mjs:159`, `beveiliging/melding.mjs:167-169`).
  - De uiterste datum telt vanaf de dag waarop de treffer is gemaakt (`beveiliging/melding.mjs:168`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `werkitem`, `projectdoc`, `feature_flag`.
- **Toets:** `beveiliging/toets.mjs:265-268`.
- **Zekerheid:** `[gecontroleerd]` voor de functie; het tabblad zelf en de toegang in `GET /api/mijn` horen bij de module Klantportaal en zijn alleen op de genoemde regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorKlant` | `beveiliging/melding.mjs:160` |
| De aanroep in My DZT (module Klantportaal) | `klantportaal/routes.mjs:384` |
| Het tabblad Security (module Klantportaal) | `klantportaal/scherm.js:411` |
