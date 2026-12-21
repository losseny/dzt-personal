# SVC-46 Cijfers

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alleen tickets, alleen lezen, geen bedragen: per week (de laatste 12) binnen, gesloten, mediane doorlooptijd en open aan het eind; per klant de top 10; per medewerker open, gesloten en doorlooptijd dit kwartaal.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** `werk.beheren` alles; ieder ander alleen zijn eigen rij, zonder weken en klanten (`werk/routes.mjs:710`, `werk/routes.mjs:715`, `werk/routes.mjs:718`).
- **Schermen:** `#cijfers`, in het menu Cijfers (`werk/scherm.js:4863-4873`).
- **Routes, functie of taak:** `GET /api/werkcijfers` (`werk/routes.mjs:708-730`).
- **Regels:** weken van maandag tot maandag in Nederland (`werk/routes.mjs:719-720`). Gesloten = Klaar op `klaar_op` (`werk/routes.mjs:722`). Doorlooptijd = mediaan van aangemaakt tot `klaar_op` in dagen met één decimaal (`werk/routes.mjs:40`). Geannuleerd en Dubbel tellen als open tot hun laatste wijziging (`werk/routes.mjs:706`, `werk/routes.mjs:724`). Per klant: open, dan gesloten dit kwartaal (`werk/routes.mjs:726-728`). Medewerkers: actief, geen agent, met `werk.gebruiken` of `werk.eigen` (`werk/routes.mjs:715`).
- **Gegevens:** leest `werkitem`, `gebruiker`, `rol_permissie`, `klant`.
- **Toets:** `werk/toets-b.mjs` (de cijfers, wie ziet wat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkcijfers'`, `DOORLOOP` | `werk/routes.mjs:708`, `werk/routes.mjs:40` |
| `cijfers` | `werk/scherm.js:4863` |
