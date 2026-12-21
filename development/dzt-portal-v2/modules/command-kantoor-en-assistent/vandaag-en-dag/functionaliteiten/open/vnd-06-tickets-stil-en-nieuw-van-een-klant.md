# VND-06 Tickets, stil en Nieuw van een klant, met Laat

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** tickets van team Service die al een week stil liggen, komen op Open met een voorstel om te herinneren, toe te wijzen of te laten rusten. Een nieuw ticket van een klant zonder eigenaar staat bij Nu. Met Laat rust een ticket 30 dagen; in het ticket zelf verandert niets.
- **Stand in v1:** aan (`vandaag/open.mjs:437-492`, `vandaag/open.mjs:738-744`). De tickets komen uit Linear of, na de overstap, uit DZT Service (`vandaag/open.mjs:443`, `dag/routes.mjs:258-260` voor de lezer in `dag/`; voor Open de lezer `service` in `server.mjs:627`).
- **Wie:** de eigenaar.
- **Schermen:** de groepen Nieuw van een klant en Tickets, stil op Open; de veeg Laat (`app.js:7809`); de Home van het portaal (`portaal/portaal.js:1123`).
- **Routes, functie of taak:** `linearRijen` (`vandaag/open.mjs:437`); `POST /api/open` met `{ laat }` (`vandaag/open.mjs:738-744`). De acties Herinner en Naar gaan als voorstel naar `POST /api/kantoor` (module kantoor-motor, `vandaag/open.mjs:428-430`).
- **Regels:**
  - Nieuw van een klant: niet intern, zonder eigenaar, nog niet begonnen, gemaakt deze of de vorige werkdag; rang 0 met alleen Laat (`vandaag/open.mjs:447-455`).
  - Stil: geen Triage of Backlog, geen status Waiting, geen einddatum in de toekomst, minder dan 50 regels geschiedenis en commentaar (`vandaag/open.mjs:458-460`). Beweging = aanmaken, of commentaar of statuswissel door een mens; de eigen beweging van de eigenaar geeft alleen rust (`vandaag/open.mjs:461-466`). Drempel `STIL_DAGEN` = 7 (`vandaag/open.mjs:436`).
  - Rust per soort: laat 30 dagen, herinnerd en toegewezen 7 dagen (`vandaag/open.mjs:436`, `vandaag/open.mjs:442`).
  - Herinneren als commentaar alleen bij een intern ticket, anders een statusvraag als concept; toewijzen alleen intern (`vandaag/open.mjs:474-484`). De collega's staan hard in de code (`vandaag/open.mjs:432-435`, namen niet overgenomen).
  - Volgorde: nieuw van een klant, dan prioriteit 1, dan bij een collega, zonder eigenaar, eigen tickets; daarbinnen over datum en het langst stil (`vandaag/open.mjs:490-491`).
  - Laat: alleen een rij met id `linear:` die nu op de eigen lijst staat, anders 404 (`vandaag/open.mjs:738-741`); schrijft `linear_stil` en audit `open.laat` (`vandaag/open.mjs:742-743`, `vandaag/open.mjs:495-496`).
  - Telt nooit mee in Nu, behalve wat nieuw is van een klant (`vandaag/open.mjs:428`, `vandaag/open.mjs:614`).
- **Gegevens:** schrijft `linear_stil`; leest `linear_stil` (`vandaag/open.mjs:497`).
- **Toets:** `vandaag/toets.mjs:918`.
- **Zekerheid:** `[gecontroleerd]`; welke bron `service` in productie leest, `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `linearRijen`, `STIL_DAGEN`, `RUST_DAGEN` | `vandaag/open.mjs:436-492` |
| `zetRust`, `leesRust` | `vandaag/open.mjs:495-497` |
| Laat in `POST /api/open` | `vandaag/open.mjs:738-744` |
