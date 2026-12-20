# URN-29 Een stuk weghalen in de Uren-app

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het uur, zijn rit en het reisuur dat erbij hoort verdwijnen samen.
- **Stand in v1:** aan; geen flag in de code van de route (`urenapp/routes.mjs:192-199`). `[gecontroleerd]`.
- **Wie:** als bij URN-04, alleen op de eigen regels (het reisuur wordt op de eigen gebruiker gezocht, `urenapp/routes.mjs:55`).
- **Schermen:** Uren-app, knop Weghalen in het stukvenster met een vraag vooraf (`urenapp/urenapp.js:1155-1162`).
- **Routes, functie of taak:** `DELETE /api/urenstuk/:id?row_version=` (`urenapp/routes.mjs:192-199`).
- **Regels:** `row_version` verplicht (`urenapp/routes.mjs:193-194`). Eerst gaan de reisuren met `reis_van` gelijk aan dit uur weg, dan het uur zelf via `DELETE /api/uren/:id` (`urenapp/routes.mjs:196-197`, `urenapp/routes.mjs:43-45`).
- **Gegevens:** schrijft `uur`, `rit`.
- **Toets:** `urenapp/toets.mjs:389`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/urenstuk/:id'`, `weg` | `urenapp/routes.mjs:192`, `urenapp/routes.mjs:43` |
