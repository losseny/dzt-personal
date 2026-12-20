# URN-11 Een goedgekeurde regel corrigeren

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beoordelaar geeft het nieuwe totaal van een vergrendelde regel; er komt een correctieregel met het verschil bij en de oorspronkelijke regel blijft staan.
- **Stand in v1:** aan voor de route; geen flag in de code van de route (`uren.mjs:855-878`). Het enige scherm, `correctieVenster`, hoort bij Command `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.goedkeuren`; niet de eigen uren, behalve de eigenaar; bij een stagiair de keurder-regel.
- **Schermen:** Command (`correctieVenster`, `app.js:1241-1256`); geen scherm in de Uren-app.
- **Routes, functie of taak:** `POST /api/uren/:id/correctie` (`uren.mjs:855-878`).
- **Regels:** niet op een correctieregel (`uren.mjs:859`); alleen op een vergrendelde regel (`uren.mjs:862`); niet als `uur.factuur` gevuld is (`uren.mjs:863`) of als de regel op een factuurregel staat (`uren.mjs:865`); de nieuwe duur is 0 tot 1440 minuten (`uren.mjs:866`); een reden is verplicht (`uren.mjs:867`); het verschil met het huidige totaal mag niet 0 zijn (`uren.mjs:868-870`). De correctieregel is vergrendeld, heeft `correctie_van`, de notitie `Correctie: <reden>` en de tarieven van de oorspronkelijke regel (`uren.mjs:871-875`). Audit `uur.gecorrigeerd` (`uren.mjs:876`).
- **Gegevens:** schrijft `uur`; leest `factuur_regel`.
- **Toets:** `toets.mjs:518`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/uren/:id/correctie'`, `correctieVenster` | `uren.mjs:855`, `app.js:1241` |
