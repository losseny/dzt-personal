# FAC-25 De mailcontrole: is de factuur verstuurd?

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor elk klaarstaand factuurconcept kijken of het in Gmail is verstuurd. Staat precies deze PDF in Verzonden, dan wordt de stand `verstuurd`; een andere PDF met dezelfde naam heet `afwijkend`. Elke 5 minuten vanzelf en op verzoek per factuur.
- **Stand in v1:** aan; de taak draait alleen als de server niet op `UREN_PG` draait (`server.mjs:2262`, `server.mjs:2358-2362`). `[gecontroleerd]`.
- **Wie:** de taak zonder gebruiker; de route met `factuur.lezen` (`facturen.mjs:644`).
- **Schermen:** knop Nu controleren in de mailkaart, met een melding van de uitkomst (`sales/schermen.js:2043-2046`, `sales/schermen.js:2058`); de kaart toont klaar, verstuurd of afwijkend (`sales/schermen.js:2055-2061`).
- **Routes, functie of taak:** `POST /api/facturen/:id/mailcontrole` (`facturen.mjs:643`); de taak `factuurmail` met interval `300_000` (`server.mjs:2358`), soort regel (`achtergrond.mjs:45`); de functie `controleerFactuurMails` (`facturen.mjs:147-162`) met `volgConcept` uit de module Mail (`gmail.mjs:280`).
- **Regels:**
  - Alleen rijen met stand `klaar` (`facturen.mjs:148`).
  - `volgConcept` krijgt een wachttijd van 30 minuten mee (`facturen.mjs:147`, `facturen.mjs:152`); wat die doet is niet nagelezen.
  - Gevonden: gelijk aan de sha256 van de rij is `verstuurd`, anders `afwijkend` met de reden; de rij krijgt tijd en `message_id` (`facturen.mjs:153-156`).
  - Bij verstuurd audit `factuur.verstuurd_gezien` op naam van de gebruiker van het concept (`facturen.mjs:157`).
  - Een fout per rij stopt de rest niet (`facturen.mjs:159`); de taak meldt `mislukt` als er een fout was (`server.mjs:2361`) en logt elke uitkomst die niet `klaar` is (`server.mjs:2360`).
  - Zonder Gmail geeft de route 503 (`facturen.mjs:645`).
  - Er wordt nooit iets verstuurd (`facturen.mjs:143-146`).
- **Gegevens:** leest en schrijft `factuur_mail`; schrijft `audit_event`.
- **Toets:** `toets.mjs:1938`.
- **Zekerheid:** `[gecontroleerd]`; `volgConcept` `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `controleerFactuurMails` | `facturen.mjs:147` |
| De taak | `server.mjs:2358` |
| `volgConcept` | `gmail.mjs:280` |
