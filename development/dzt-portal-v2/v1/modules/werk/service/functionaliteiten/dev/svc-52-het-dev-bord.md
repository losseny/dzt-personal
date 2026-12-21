# SVC-52 Het Dev-bord

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle dev-items (DZT-nummers) behalve Geannuleerd en Dubbel in vijf kolommen (Backlog, Te doen, Bezig, Review, Klaar), met filters op eigenaar, product, label en prioriteit, een tab Lijst en per product een voortgangsbalk. Slepen naar een andere kolom zet de status, met 10 seconden Ongedaan.
- **Stand in v1:** achter `werk`; slepen alleen als het portaal schrijft (`werk/scherm.js:3237`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, anders 404 (`werk/routes.mjs:295`). Een stagiair of partner ziet een dev-item op zijn naam alleen in Mijn werk (`werk/routes.mjs:291`, `werk/kern.mjs:252-253`).
- **Schermen:** `#dev`, in het menu Dev (`werk/scherm.js:3229-3279`, `werk/scherm.js:4995`).
- **Routes, functie of taak:** `GET /api/werkdev` (`werk/routes.mjs:294-308`); slepen via `PUT /api/werk/:id` met `row_version` (`werk/scherm.js:3238-3246`).
- **Regels:** Triage staat in Backlog en Wacht in Bezig (`werk/kern.mjs:66-67`). Filters: eigenaar (id of zonder), product uit de vaste lijst, label (hooguit 60 tekens), prioriteit 0 tot 4 (`werk/routes.mjs:296-300`, `werk/kern.mjs:74-77`). Hooguit 500 items, op prioriteit (0 als laatste) en dan laatste wijziging (`werk/routes.mjs:301-302`). De voortgang per product telt Klaar van het totaal zonder Geannuleerd en Dubbel, zonder filter (`werk/kern.mjs:79-84`, `werk/routes.mjs:306`). De labellijst is de vaste dev-labels plus wat erop staat; een kaart met het label security krijgt een rode rand (`werk/kern.mjs:65`, `werk/routes.mjs:305`, `werk/scherm.js:3249`). Dev-items staan niet in Wie doet wat (`werk/routes.mjs:692-693`).
- **Gegevens:** leest `werkitem`, `gebruiker`, `klant`, `project`, `care_contract`.
- **Toets:** `werk/toets-dev.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkdev'` | `werk/routes.mjs:294` |
| `PRODUCTEN`, `REPOS`, `DEV_LABELS`, `DEV_KOLOMMEN`, `devKolom`, `devFilter`, `devVoortgang` | `werk/kern.mjs:63-84` |
| `devBord` | `werk/scherm.js:3234` |
