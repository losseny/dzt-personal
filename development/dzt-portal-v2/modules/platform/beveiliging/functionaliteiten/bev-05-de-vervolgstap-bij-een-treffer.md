# BEV-05 De vervolgstap bij een treffer

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke treffer rekent het systeem uit wat er moet gebeuren, op welke apparaten, wie het kan oppakken, uiterlijk wanneer, hoe lang het duurt en of er een contract is.
- **Stand in v1:** aan.
- **Wie:** wie de lijst mag zien (BEV-07); de vervolgstap staat ook in het ticket (BEV-06) en in de offerte (BEV-08).
- **Schermen:** de kaart per treffer op de pagina Beveiliging in Service, met Wat, Waar, Wie, Wanneer en Hoe lang (`werk/scherm.js:1422-1428`).
- **Routes, functie of taak:** geen eigen route; `metOpvolging` (`beveiliging/bot.mjs:140-147`) wordt gebruikt door `GET /api/beveiliging` (`beveiliging/bot.mjs:264`), `POST /api/beveiliging/:id/offerte` (`beveiliging/bot.mjs:278`) en `ticketRonde` (`beveiliging/bot.mjs:173`); de pure functie `opvolging` (`beveiliging/match.mjs:200-222`).
- **Regels:**
  - Wat, Microsoft: bij de maandmelding "Installeer de Windows- en .NET-updates van deze maand" met per Windows-versie hooguit drie KB-nummers; bij een losse melding de update voor dat nummer met hooguit zes KB-nummers (`beveiliging/match.mjs:205-209`).
  - Wat, de rest: "Werk <product> bij", met de versie die het oplost als de melding een bovengrens noemt (`beveiliging/match.mjs:211-212`, `beveiliging/match.mjs:74-82`).
  - Bij de zekerheid waarschijnlijk komt erbij dat de versie eerst moet worden bekeken en ingevuld; zonder contract komt erbij dat er niets gebeurt zonder akkoord van de klant en de eigenaar (`beveiliging/match.mjs:214-215`).
  - Waar: de namen van de apparaten, hooguit acht en daarna het aantal dat overblijft (`beveiliging/match.mjs:202-203`).
  - Wie: de vaste techneut van het lopende Care-contract van de klant of van de klant waar hij via loopt; anders de support van de week uit `dienstNu`; anders de tekst "support van de week" zonder persoon (`beveiliging/bot.mjs:128-137`, `beveiliging/match.mjs:217`). Het is een voorstel: het ticket wordt aan niemand toegewezen (`beveiliging/bot.mjs:180`).
  - Wanneer en prioriteit: misbruikt 2 werkdagen en prioriteit 1; kritiek 5 werkdagen en prioriteit 2; de rest 20 werkdagen en prioriteit 3 (`beveiliging/match.mjs:177-181`). Werkdagen zijn maandag tot en met vrijdag; de functie kijkt niet naar feestdagen (`beveiliging/match.mjs:170-174`).
  - De termijn telt vanaf de dag waarop de treffer is gemaakt (`beveiliging/bot.mjs:145`).
  - Hoe lang: een raming in vaste minuten met de rekensom erbij. Microsoft 60 per server en 20 per client; XProtect 120 per server en 15 per client; TeamViewer en RustDesk 15 per apparaat; de rest 30 plus 3 per apparaat (`beveiliging/match.mjs:184-193`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `projectdoc`, `care_contract`, `klant`, `gebruiker` en via `dienstNu` de tabellen van het supportrooster (module Werk).
- **Toets:** `beveiliging/toets.mjs:26` (`plusWerkdagen`), `beveiliging/toets.mjs:153-161` (de vervolgstap in de lijst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `metOpvolging`, `wieVoor` | `beveiliging/bot.mjs:140`, `beveiliging/bot.mjs:128` |
| `opvolging`, `termijn`, `raming`, `urenTekst`, `plusWerkdagen`, `oplossing` | `beveiliging/match.mjs:200`, `beveiliging/match.mjs:177`, `beveiliging/match.mjs:184`, `beveiliging/match.mjs:194`, `beveiliging/match.mjs:170`, `beveiliging/match.mjs:74` |
| `dienstNu` (module Werk) | `werk/escalatie.mjs:76` |
