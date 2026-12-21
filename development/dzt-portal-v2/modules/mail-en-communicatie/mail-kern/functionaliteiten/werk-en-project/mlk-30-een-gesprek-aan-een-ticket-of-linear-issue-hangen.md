# MLK-30 Een gesprek aan een ticket of Linear-issue hangen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gesprek hangt aan één bestaand ticket. Leest het portaal de tickets zelf (na de overstap), dan komt het ticket uit `werkitem`; anders een Linear-issue, eerst teruggelezen bij Linear. Er wordt niets in Linear geschreven. Zoeken op sleutel of een woord uit de titel.
- **Stand in v1:** twee wegen. Met `portaalLeest` waar: tickets uit Service, recht `werk.gebruiken` (`mail/werk.mjs:141-142`). Anders: Linear, recht `mail.beheer` en de flag `mail.linear` (false, `migraties/107-mail-werk-en-uren.sql:38`; `mail/werk.mjs:143-144`). Welke weg in productie geldt, is `[onbekend]`.
- **Wie:** zie Stand; koppelen alleen als `editor` (`mail/werk.mjs:148`).
- **Schermen:** Command `#gesprek/<id>`, het vak Ticket of Linear met zoekhulp (`app.js:4172-4183`, `app.js:4227-4230`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/linear` met `{ identifier }` (`mail/routes.mjs:754`); `GET /api/v1/threads/:id/tickets?q=` (`mail/routes.mjs:755`); `koppelLinear` (`mail/werk.mjs:140-163`); `zoekTickets` (`mail/werk.mjs:126-134`); `leesLinearIssue` (`mail/werk.mjs:37-57`); `leesTicket` (`mail/werk.mjs:60-64`).
- **Regels:** de sleutel heeft de vorm `ABC-123` (`mail/werk.mjs:25`, `mail/werk.mjs:147`); `null` ontkoppelt (`mail/werk.mjs:153`). Het netwerk gaat buiten de transactie (`mail/werk.mjs:149`). Linear: een POST naar de GraphQL-api met timeout 15 000 ms en zonder redirect; fouten worden vaste codes; de url moet op `linear.app` staan (`mail/werk.mjs:40-56`). Zoeken pas vanaf 2 tekens, op sleutel of woord (`mail/werk.mjs:130-133`); zoeken vraagt `portaalLeest` en `werk.gebruiken` (`mail/werk.mjs:127-128`). De koppeling staat in `mail_thread_linear` met de sleutel als identifier (`mail/werk.mjs:154-157`). Audit `mail.ticket_gekoppeld`, `mail.linear_gekoppeld` of de ontkoppelde vorm (`mail/werk.mjs:158-159`).
- **Gegevens:** schrijft `mail_thread_linear`, `operations`, `audit_event`; leest `werkitem` via `zoekWerk`.
- **Toets:** `mail/toets.mjs:466`, `mail/toets.mjs:539-542`.
- **Zekerheid:** `[gecontroleerd]`. `portaalLeest` en `zoekWerk` staan in `werk/lezers.mjs` en zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelLinear`, `zoekTickets`, `leesLinearIssue`, `leesTicket`, `IDENT` | `mail/werk.mjs:140`, `mail/werk.mjs:126`, `mail/werk.mjs:37`, `mail/werk.mjs:60`, `mail/werk.mjs:25` |
