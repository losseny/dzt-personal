# SVC-09 Een nieuw ticket maken

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team maakt met de hand een ticket: titel, klant, project, omschrijving, prioriteit, wie en een datum. Met Al opgelost wordt het meteen gesloten met de sluitopmerking.
- **Stand in v1:** achter `werk` en `werk.schrijver` (`werk/routes.mjs:624`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`.
- **Schermen:** de knop + Ticket op Mijn werk, Tickets en de klantkaart (`werk/scherm.js:1629-1656`, `werk/scherm.js:838`).
- **Routes, functie of taak:** `POST /api/werk` (`werk/routes.mjs:623-637`) via `maakTicket` (SVC-10); bij Al opgelost daarna `POST /api/werk/:id/sluit` (SVC-14, `werk/scherm.js:1645-1650`).
- **Regels:** titel 1 tot 500 tekens, omschrijving tot 100000, prioriteit 0 tot 4, een geldige datum (`werk/routes.mjs:625-629`). Wie: iemand uit `TEAM` of niemand (`werk/routes.mjs:630`, `werk/kern.mjs:459-460`). Een project moet van de gekozen klant zijn (`werk/routes.mjs:632-633`). Zonder eigenaar komt het in Triage, met eigenaar in Te doen (`werk/routes.mjs:108`). Bron `hand` (`werk/routes.mjs:634`). Audit `werkitem.nieuw` (`werk/routes.mjs:635`). Het scherm zegt dat het ticket intern blijft (`werk/scherm.js:1641`).
- **Gegevens:** schrijft `werkitem`; leest `klant`, `project`, `gebruiker`, `rol_permissie`.
- **Toets:** `werk/toets-service.mjs` (gelijktijdig tickets maken); `werk/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk'` | `werk/routes.mjs:623` |
| `nieuwTicketBlad`, `nieuwKnop` | `werk/scherm.js:1629`, `werk/scherm.js:1656` |
