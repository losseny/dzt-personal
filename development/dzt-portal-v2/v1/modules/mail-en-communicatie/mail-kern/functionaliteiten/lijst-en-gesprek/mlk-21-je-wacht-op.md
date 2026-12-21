# MLK-21 Je wacht op

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gesprekken waarin de gebruiker het laatst schreef en waar hij nog op antwoord wacht, met apart wat om een vaste reden niet getoond wordt.
- **Stand in v1:** aan (`mail/routes.mjs:691-692`). De logica (`wachtLijst`) staat in `mail/wachten.mjs`, dat bij de module mail-weging-en-concepten hoort. `[gecontroleerd]` voor de route.
- **Wie:** wie een grant heeft.
- **Schermen:** Command `#mail`, map Je wacht op (`app.js:3436-3455`, `app.js:3471`); de werklijst (MLK-34).
- **Routes, functie of taak:** `GET /api/v1/waiting` (`mail/routes.mjs:691-692`).
- **Regels:** `threads` zijn de gesprekken met `waiting`; `hidden` de rest, met alleen id, onderwerp, regel, oordeel en collega (`mail/routes.mjs:691-692`). Het scherm noemt de laatste 14 dagen en de redenen afgerond, elders, systeemadres, bij een collega, offerte en prijsaanvraag (`app.js:3439`, `app.js:3449`).
- **Gegevens:** via `wachtLijst` (niet gelezen).
- **Toets:** `mail/toets.mjs:708` (Gevraagd aan jou en Je wacht op), `mail/toets.mjs:990-1003`.
- **Zekerheid:** `[gecontroleerd]` voor de route en het scherm; de regels van `wachtLijst` zijn hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /waiting'`, `wachtLijst`, `toonWachten` | `mail/routes.mjs:691`, `mail/wachten.mjs:30`, `app.js:3436` |
