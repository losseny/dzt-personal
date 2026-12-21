# PRV-41 Strategie: een besluit zetten of een vraag aanpassen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een bestaande vraag een besluit, status of aanvulling zetten. Een vraag weggooien kan niet; een ander besluit krijgt de
  status `herzien`.
- **Stand in v1:** aan; geen flag. Geen knop op het scherm: via de tool `strategie_vastleggen` met `vraag_id` (PRV-42).
- **Wie:** de eigenaar.
- **Schermen:** geen; het resultaat staat op `/portaal#strategie`.
- **Routes, functie of taak:** `PUT /api/strategie/:id` (`strategie/routes.mjs:63-78`).
- **Regels:**
  - Dezelfde keuring als bij een nieuwe vraag, maar `row_version` is verplicht en `opdracht_id` verboden (`strategie/kern.mjs:47`,
    `strategie/routes.mjs:66`).
  - Een onbekend id geeft 404; een andere `row_version` 409 (`strategie/routes.mjs:67-69`).
  - Na de wijziging moet een besloten of herziene vraag nog een besluit hebben (`strategie/routes.mjs:70`).
  - Alleen de meegegeven velden veranderen; `gewijzigd` en `row_version` gaan mee (`strategie/routes.mjs:72-75`).
  - Verwijderen kan niet: de rol van de app heeft geen DELETE op `strategie_vraag` (`migraties/1297-strategie.sql:52`).
  - Audit `strategie.wijzig` met de veldnamen en de status (`strategie/routes.mjs:76`).
- **Gegevens:** schrijft `strategie_vraag`.
- **Toets:** `strategie/toets.mjs:81`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/strategie/:id'` | `strategie/routes.mjs:63` |
| rechten op de tabellen | `migraties/1297-strategie.sql:48-54` |
