# VND-26 Het overzicht: deadlines, team, verstuurd en lopende zaken

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat niet al in het moment, de dag of Open zit: deadlines van vandaag tot over zeven dagen en wat verstreken is, het team per collega, vragen van buiten aan een teamlid met de eigenaar in Cc, wat vandaag verstuurd is, een radar op werk van collega's en de lopende zaken met wie de bal heeft.
- **Stand in v1:** aan (`dag/routes.mjs:866-951`). Op het portaal toegestaan voor de eigenaar (`server.mjs:287`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:867`).
- **Schermen:** Je dag (`app.js:3636`); de Home van het portaal (`portaal/portaal.js:134`); de tips van de Strategy board (`server.mjs:1679`).
- **Routes, functie of taak:** `GET /api/overzicht` (`dag/routes.mjs:866`); `deadlinesUit` (`vandaag/overzicht.mjs:27`), `teamUit` (`vandaag/overzicht.mjs:53`), `ccVragenUit` (`vandaag/overzicht.mjs:81`), `verstuurdUit` (`vandaag/overzicht.mjs:98`), `balVan` (`vandaag/overzicht.mjs:120`), `zakenUit` (`vandaag/overzicht.mjs:145`), `filterZaken` (`vandaag/overzicht.mjs:221`), `ticketsUit` (`vandaag/overzicht.mjs:250`).
- **Regels:**
  - Deadlines: open todo's, tickets van team Service, verstuurde offertes (geldig tot), open zakelijke ketens en projectfases; `DEADLINE_DAGEN` = 7; ouder dan `OUD_DAGEN` = 14 dagen krijgt `oud`; vandaag en verstreken eerst, het dichtst bij vandaag vooraan (`vandaag/overzicht.mjs:16`, `vandaag/overzicht.mjs:27-45`).
  - Team: per collega open, bezig, vandaag klaar, de drie laatst bewogen tickets en stil vanaf 7 dagen; niet gelezen = `null`, nooit 0 (`vandaag/overzicht.mjs:53-71`).
  - Cc-vragen de laatste vijf dagen: groen (DZT antwoordde vandaag), oranje, rood (langer dan één werkdag) (`dag/routes.mjs:890-902`, `vandaag/overzicht.mjs:76-95`). De teamleden staan hard in de SQL en de code (`dag/routes.mjs:898`, `vandaag/overzicht.mjs:73`, namen niet overgenomen).
  - Verstuurd: uitgaand van vandaag, hooguit 20, met `viaCommand` als het via Verstuur ging; privégesprekken vallen weg (`dag/routes.mjs:880-888`).
  - Zaken: één regel per gesprek; de bal bij jij, team, hen of klaar; jij aan zet alleen een echte vraag van de laatste `JIJ_DAGEN` = 7 dagen, wacht op hen alleen met een vraag of toezegging van de laatste `HEN_DAGEN` = 14 dagen; hooguit 60 (`vandaag/overzicht.mjs:120-232`, `dag/routes.mjs:916-933`).
  - "Concept klaar" alleen als het concept echt in Gmail staat (`dag/routes.mjs:934-946`).
  - Wat niet te lezen was, staat in `niet` (`dag/routes.mjs:869-870`, `dag/routes.mjs:950`).
- **Gegevens:** leest `offerte`, `klant`, `mail_messages`, `mailbox_grants`, `mailboxes`, `mail_verstuurd`, `mail_threads`, `mail_bak`, `mail_weging`, `audit_event`, `mail_thread_linear`.
- **Toets:** `[onbekend]`; geen blokkop over `/api/overzicht` gevonden in de gelezen koppen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/overzicht` | `dag/routes.mjs:866-951` |
| `ZAAK_SQL`, `TICKET_SQL`, `GEKOPPELD_SQL` | `vandaag/overzicht.mjs:235`, `vandaag/overzicht.mjs:259`, `vandaag/overzicht.mjs:261` |
