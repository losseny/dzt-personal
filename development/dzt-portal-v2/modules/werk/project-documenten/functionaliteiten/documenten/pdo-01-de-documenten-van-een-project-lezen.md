# PDO-01 De documenten van een project lezen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van Drive-documenten die aan een project hangen, met titel, soort, status, versie, link, de gekoppelde taak of het ticket en de stand van de eigen kopie. Filteren kan op soort en status.
- **Stand in v1:** aan; de route kijkt naar de vlag `werk` (`documenten/routes.mjs:57`, `werk/spiegel.mjs:19`). Op de projectpagina in Werk staat het vak Bestanden; dat vak krijgt zijn regels uit de route van de projectpagina, niet uit deze route (`werk/projecten.mjs:415-416`). `[gecontroleerd]`.
- **Wie:** het team met `werk.gebruiken`, niet het agent-account (`documenten/routes.mjs:57`). Een partner krijgt in het vak Bestanden een lege lijst (`werk/projecten.mjs:415`).
- **Schermen:** Werk, projectpagina `#project/<id>`, vak Bestanden (`werk/scherm.js:2273-2277`): titel als link naar Drive, status en versie, soort, "via Claude", de herkomst en een link "kopie" als de kopie klaar is.
- **Routes, functie of taak:** `GET /api/projectdocumenten/:id` (`documenten/routes.mjs:62-69`).
- **Regels:** het project moet bestaan, anders 404 (`documenten/routes.mjs:58`); `soort` en `status` in de query moeten in `SOORTEN` en `STATUSSEN` staan (`documenten/routes.mjs:15-16`, `documenten/routes.mjs:65-66`); volgorde op `updated_at` aflopend (`documenten/routes.mjs:67-68`). De bytes van de kopie komen niet mee (`documenten/routes.mjs:26`). Het vak Bestanden zet vervallen documenten onderaan (`werk/projecten.mjs:416`).
- **Gegevens:** leest `documenten`, `project`.
- **Toets:** `documenten/toets.mjs:77` (op de projectpagina), `documenten/toets.mjs:42` (alleen het team).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakDocumentRoutes`, `toegang`, `'GET /api/projectdocumenten/:id'` | `documenten/routes.mjs:55`, `documenten/routes.mjs:56`, `documenten/routes.mjs:62` |
| `BESTAND_SOORT`, `BESTAND_STATUS`, vak Bestanden | `werk/scherm.js:2337-2338`, `werk/scherm.js:2273` |
