# URN-06 Weekstatus en weekoverzicht lezen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per medewerker en per week de status, de reden of opmerking, wie beoordeelde, het totaal en de normuren.
- **Stand in v1:** aan; geen flag in de code van de route (`uren.mjs:789-806`). Van de schermen zijn Command `#uren` en `#beoordelen` doorgestuurd (`app.js:121-122`, `app.js:389-390`, `app.js:129-143`). `[gecontroleerd]`.
- **Wie:** iedereen voor zichzelf; met `uur.alle.lezen` voor een ander of voor iedereen.
- **Schermen:** Command (`#uren`, `#beoordelen`, Je dag, teller in het menu); Uren-app (Mijn week, Rapport).
- **Routes, functie of taak:** `GET /api/weken?van=&tot=&gebruiker=` (`uren.mjs:789-806`).
- **Regels:** de periode is hooguit 190 dagen (`uren.mjs:791`). `gebruiker=alle` geeft alle actieve gebruikers van wie de rol `uur.eigen` heeft (`uren.mjs:803`). Het totaal is de som van alle regels in die week op het moment van lezen (`uren.mjs:798`); de norm is `gebruiker.uren_week` maal 60 (`uren.mjs:799`).
- **Gegevens:** leest `gebruiker`, `uur_week`, `uur`, `rol_permissie`.
- **Toets:** `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/weken'` | `uren.mjs:789` |
