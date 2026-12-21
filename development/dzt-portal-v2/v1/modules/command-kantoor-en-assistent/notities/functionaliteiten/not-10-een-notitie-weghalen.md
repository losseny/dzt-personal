# NOT-10 Een notitie weghalen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt een notitie weg. Weghalen is een markering; de rij blijft bestaan zodat een ander toestel het via `?sinds=` ook hoort.
- **Stand in v1:** aan (`notities.mjs:322-328`).
- **Wie:** `notitie.schrijven` en de notitie moet zichtbaar zijn (`notities.mjs:323-324`). Er is geen controle op de maker: wie een gedeelde notitie ziet, kan hem weghalen `[gecontroleerd]`.
- **Schermen:** Command, knop Weghalen met bevestiging (`app.js:2232-2235`); portaal, knop Weghalen met Ja of Nee (`portaal/portaal.js:2305-2308`).
- **Routes, functie of taak:** `DELETE /api/notities/:id` (`notities.mjs:322-328`).
- **Regels:** zet `verwijderd_op`, `gewijzigd_op` en `gewijzigd_door` en verhoogt `row_version` (`notities.mjs:325`). Er komt geen versie bij. Audit `notitie.verwijderd` (`notities.mjs:326`). Een verwijderde notitie is uit de lijst, het lezen, Voorbereiden, de dossierronde en het klantdossier (`notities.mjs:101`, `notities.mjs:109`, `notities.mjs:260`, `notitie-dossier.mjs:231`, `notities.mjs:192`).
- **Gegevens:** schrijft `notitie`; `audit_event`.
- **Toets:** `toets.mjs:2311` (weghalen in het blok notities).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/notities/:id'` | `notities.mjs:322` |
