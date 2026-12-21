# DEC-04 Een bon weghalen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker haalt zijn eigen bon weg zolang de week open is.
- **Stand in v1:** aan; geen flag (`declaraties.mjs:121-127`).
- **Wie:** `decl.eigen`, alleen de eigen bon (`declaraties.mjs:60`).
- **Schermen:** knop Weghalen in het bonvenster van Command, met een bevestiging (`app.js:1950-1952`) en in dat van de Uren-app (`urenapp/urenapp.js:267-269`).
- **Routes, functie of taak:** `DELETE /api/declaraties/:id` (`declaraties.mjs:121`).
- **Regels:**
  - Dezelfde voorwaarden als aanpassen: eigen bon, open week, niet in een bundel (`declaraties.mjs:122`, `declaraties.mjs:58-64`).
  - Geen `row_version`-controle (`declaraties.mjs:121-127`).
  - De rij wordt echt verwijderd, niet gemarkeerd (`declaraties.mjs:123`).
  - Daarna worden de vanzelf-akkoorden van die dag opnieuw beoordeeld (DEC-17, `declaraties.mjs:124`) en komt `declaratie.verwijderd` in het logboek (`declaraties.mjs:125`).
- **Gegevens:** schrijft `declaratie`, `audit_event`.
- **Toets:** geen toets gevonden die alleen het weghalen dekt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DELETE /api/declaraties/:id` | `declaraties.mjs:121-127` |
