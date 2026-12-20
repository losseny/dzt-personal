# BEV-08 Offerte-concept bij een klant zonder contract

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt met één klik bij een treffer zonder contract een offerte-concept voor het uitvoeren van de update, op afstand of op locatie.
- **Stand in v1:** aan; werkt in elke stand van de bot.
- **Wie:** alleen de eigenaar (`beveiliging/bot.mjs:273`).
- **Schermen:** de knoppen Offerte op afstand en Offerte op locatie op de kaart, alleen voor de eigenaar bij een rij zonder contract en zonder offerte (`werk/scherm.js:1408-1411`). Na het maken toont de kaart het offertenummer (`werk/scherm.js:1407`).
- **Routes, functie of taak:** `POST /api/beveiliging/:id/offerte` (`beveiliging/bot.mjs:272-292`); binnen de route de interne aanroep van `POST /api/offerteconcept` van de module Sales (`beveiliging/bot.mjs:287`, `server.mjs:1065`).
- **Regels:**
  - `soort` is `afstand` of `locatie`, anders 400 (`beveiliging/bot.mjs:274`).
  - De treffer wordt in de transactie vastgezet (`FOR UPDATE`) (`beveiliging/bot.mjs:250`).
  - Met contract: 409 "deze klant heeft een contract: dat wordt een ticket" (`beveiliging/bot.mjs:276`). Bestaat er al een offerte: 409 (`beveiliging/bot.mjs:277`).
  - Op afstand: één keer de opstart plus uren, minstens 4, naar boven afgerond uit de raming. Op locatie: dagen van 480 minuten, minstens 1 (`beveiliging/bot.mjs:279-282`). De productcodes staan vast in de code (`beveiliging/bot.mjs:281-282`); de prijzen komen niet uit deze module.
  - De scope noemt de update, wat er gebeurt (zonder de zinnen over het contract en de onbekende versie), de systemen en de raming (`beveiliging/bot.mjs:283-286`).
  - Het concept is van de soort `kort` met één onderdeel (`beveiliging/bot.mjs:287-288`).
  - De treffer krijgt de stand `offerte` en het id van de offerte (`beveiliging/bot.mjs:289`).
  - Audit `beveiliging.offerte` met het id van de offerte en de soort (`beveiliging/bot.mjs:290`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `klant`, `projectdoc`; schrijft `advisory_treffer`, `audit_event` en via de route van Sales `offerte`.
- **Toets:** `beveiliging/toets.mjs:174-188`.
- **Zekerheid:** `[gecontroleerd]`; wat `POST /api/offerteconcept` doet is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/beveiliging/:id/offerte`, `trefferVoor` | `beveiliging/bot.mjs:272`, `beveiliging/bot.mjs:248` |
| De knoppen op de kaart | `werk/scherm.js:1408` |
| `intern` (de route van een andere module aanroepen) | `server.mjs:1065` |
