# PDO-22 Meldingen zonder documentatie koppelen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een apparaat dat de monitoring bij dit project meldt maar nog aan geen regel hangt, koppelen aan een bestaande regel of er een nieuwe regel van maken. Daarna staan zijn meldingen in het profiel.
- **Stand in v1:** aan (`werk/projectdoc.mjs:278-299`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`werk/projectdoc.mjs:281`, `werk/projectdoc.mjs:284`); de lijst alleen voor het team met de vlag `werk` (`werk/projectdoc.mjs:271`). Niet in de lijst van de partner (`server.mjs:341-343`).
- **Schermen:** Werk `#doc/<project>`, blok "Meldingen zonder documentatie" met een keuze "Koppel aan …" (een regel met hetzelfde IP staat voorgekozen) of een nieuwe regel per soort (`werk/scherm.js:2467-2484`).
- **Routes, functie of taak:** `POST /api/projectdocmelding/:id` (id = apparaat uit de monitoring) (`werk/projectdoc.mjs:280`).
- **Regels:** het apparaat moet een project hebben (`werk/projectdoc.mjs:283`); 409 als het al aan een regel hangt (`werk/projectdoc.mjs:285`). Nieuw: soort camera, server, client, netwerk of intercom, met naam (hooguit 120 tekens) en IP van het apparaat en stand `check` (`werk/projectdoc.mjs:287-290`). Bestaand: de regel moet van hetzelfde project zijn (`werk/projectdoc.mjs:292-294`). Audit `projectdoc.melding.koppel` (`werk/projectdoc.mjs:297`).
- **Gegevens:** schrijft `apparaat.projectdoc_id`, `projectdoc`; leest `apparaat`, `apparaat_melding`.
- **Toets:** `werk/toets-projectdoc.mjs:668`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectdocmelding/:id'`, `losBlok` | `werk/projectdoc.mjs:280`, `werk/scherm.js:2467` |
