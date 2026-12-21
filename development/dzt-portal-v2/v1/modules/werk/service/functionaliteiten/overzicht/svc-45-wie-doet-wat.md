# SVC-45 Wie doet wat

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één lijst van al het open werk van het team, tickets en projecttaken samen: een teamtabel per persoon (open werk, hoge prioriteit, over de datum, 7+ dagen stil; ook wie niets heeft en Zonder eigenaar) en daaronder de lijst van de gekozen cel met snelle acties per regel: Prio, Sluiten, Vraag update en Overdragen, ook voor meerdere regels tegelijk.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, anders 404 (`werk/routes.mjs:686`); een stagiair en een partner niet. Acties alleen als het portaal schrijft (`werk/scherm.js:3326`).
- **Schermen:** `#wie`, in het menu Wie doet wat; `#wie/zonder` en `#wie/zonder/over` als link met filter (`werk/scherm.js:3280-3410`, `werk/scherm.js:4995`).
- **Routes, functie of taak:** `GET /api/werkwie` (`werk/routes.mjs:685-699`) met `leesOpenWerk`, `isOver` en `isStil` (`werk/signalen.mjs:16-35`). De acties gebruiken `PUT /api/werk/:id`, `POST /api/werkbulk`, `POST /api/werk/:id/sluit` en voor projecttaken `PUT /api/projectstappen/:id`; Vraag update is `POST /api/werkupdate` (module projecten) (`werk/scherm.js:3288`, `werk/scherm.js:3316-3323`, `werk/scherm.js:3363`).
- **Regels:** dev-items staan niet in deze lijst (`werk/routes.mjs:692-693`). Stil = 7 kalenderdagen of meer zonder beweging, niet bij Backlog of Wacht; over de datum telt niet bij Backlog (`werk/signalen.mjs:8`, `werk/signalen.mjs:33-35`). Hoog = urgent of hoog (`werk/routes.mjs:693`). De badges komen van de server, dus elke teller is de lijst die hij opent (`werk/routes.mjs:690-691`). Het team plus wie niet meer in het team zit maar nog werk heeft (`werk/routes.mjs:695-697`). Een open verzoek om een update staat bij de regel (`werk/routes.mjs:688-694`). Zonder keuze geen lijst; met keuze de eerste 25 en Toon alle (`werk/scherm.js:3391-3396`). Backlog meetellen is een vinkje (`werk/scherm.js:3373`). Een 409 zegt dat een collega je voor was (`werk/scherm.js:3293-3297`).
- **Gegevens:** leest `werkitem`, `projectstap`, `projectstap_opmerking`, `werkbericht`, `werk_updatevraag`, `gebruiker`, `klant`, `project`.
- **Toets:** `werk/toets-service.mjs` (Wie doet wat, badges = lijst, de snelle acties).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkwie'` | `werk/routes.mjs:685` |
| `leesOpenWerk`, `isOver`, `isStil` | `werk/signalen.mjs:16`, `werk/signalen.mjs:34`, `werk/signalen.mjs:35` |
| `wieDoetWat` | `werk/scherm.js:3280` |
