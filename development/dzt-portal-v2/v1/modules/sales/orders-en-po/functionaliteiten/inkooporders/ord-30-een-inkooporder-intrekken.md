# ORD-30 Een inkooporder intrekken

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team trekt een PO in. Het nummer blijft bestaan, de inkoopregel gaat terug van besteld als dat kan en in Drive krijgt de PDF "INGETROKKEN" voor zijn naam. Er wordt niets verwijderd.
- **Stand in v1:** achter de flag `werk`, beginwaarde false (`inkooporder/inkooporder.mjs:119`, `migraties/1020-werk.sql:135`). `[gecontroleerd]`.
- **Wie:** het team, zoals ORD-27.
- **Schermen:** de knop Intrekken bij een PO in `/inkooporder#project/<id>` en `#stap/<id>`, met een bevestiging die zegt dat de collega de leverancier zelf moet laten weten dat hij vervalt (`inkooporder/scherm.js:10-14`).
- **Routes, functie of taak:** `POST /api/inkooporder/:id/intrekken` (`inkooporder/inkooporder.mjs:202-222`).
- **Regels:**
  - Onbekend 404; al ingetrokken 409 (`inkooporder/inkooporder.mjs:205-206`).
  - Zet `ingetrokken_op` en `ingetrokken_door` (`inkooporder/inkooporder.mjs:207`).
  - De taak gaat terug naar `orderstatus_voor` alleen als hij nog op 3 staat, de stand ervoor lager was en er geen andere geldige PO op die taak is (`inkooporder/inkooporder.mjs:208-214`).
  - Audit `inkooporder.ingetrokken` met de stap en eventueel de orderstatus (`inkooporder/inkooporder.mjs:215`).
  - Drive: alleen de naam wijzigt; mislukt dat, dan blijft de PO in het portaal ingetrokken en geeft de route `drive: 'ongewijzigd'` (`inkooporder/inkooporder.mjs:216-221`).
  - De database laat de app alleen `drive_bestand_id`, `ingetrokken_op` en `ingetrokken_door` wijzigen en niets verwijderen (`migraties/1410-inkooporder.sql:29-34`).
  - Het scherm stuurt geen Idempotency-Key (`inkooporder/scherm.js:13`).
- **Gegevens:** schrijft `inkooporder`, `projectstap`, `project`, `audit_event`; extern Google Drive.
- **Toets:** `inkooporder/toets.mjs:129-145`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkooporder/:id/intrekken'`, `lijst` (scherm) | `inkooporder/inkooporder.mjs:202`, `inkooporder/scherm.js:6` |
