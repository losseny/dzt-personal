# KPO-09 Een ticket openen en antwoorden

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant opent een eigen ticket, leest de berichten van het portaal en antwoordt zolang het ticket open is.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** alleen rol `klant` (`klantportaal/routes.mjs:569`).
- **Schermen:** `/mijn#ticket/<sleutel>` (`klantportaal/scherm.js:359-369`).
- **Routes, functie of taak:** `POST /api/mijnreactie` met `ticket` (`klantportaal/routes.mjs:591-599`).
- **Regels:** dezelfde lengte en hetzelfde plafond van 30 per dag als bij een actie (`klantportaal/routes.mjs:570-575`). De sleutel heeft de vorm `AAA-123` (`klantportaal/routes.mjs:591-592`). Alleen een ticket van deze klant met `klant_ziet`, niet `dubbel` (`klantportaal/routes.mjs:593`); gesloten of geannuleerd geeft 409 (`klantportaal/routes.mjs:595`). Het bericht komt als `werkbericht` van soort `portaal`, niet intern; `werkitem.gewijzigd` schuift op (`klantportaal/routes.mjs:596-597`). Status en eigenaar veranderen niet (`klantportaal/routes.mjs:562-563`). Wie een melding krijgt, regelt de trigger uit migratie 1222 `[alleen documentatie]` (`migraties/1222-mijn-gesprek.sql:25`). Audit `klantportaal.reactie` (`klantportaal/routes.mjs:598`).
- **Gegevens:** schrijft `werkbericht`, `werkitem`, `audit_event`.
- **Toets:** geen eigen kop gevonden in `klantportaal/toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de route; de melding `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mijnreactie'` (ticket) | `klantportaal/routes.mjs:591` |
| `ticketDetail`, `berichten` | `klantportaal/scherm.js:359`, `klantportaal/scherm.js:334` |
