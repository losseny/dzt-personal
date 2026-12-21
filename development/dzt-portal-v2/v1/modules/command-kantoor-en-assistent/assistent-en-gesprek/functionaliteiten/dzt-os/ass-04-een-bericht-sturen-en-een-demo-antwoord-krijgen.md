# ASS-04 Een bericht sturen en een demo-antwoord krijgen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app stuurt een tekstvraag in een sessie en krijgt een antwoord met een rol, een tekst, kaarten en eventueel voorstellen. Het antwoord komt altijd uit een vaste lijst voorbeelden (fixtures), niet uit een taalmodel.
- **Stand in v1:** aan, alleen demo: `assistent/demo-fixtures.json` (`assistent/api.mjs:5`, `assistent/api.mjs:16`). `[gecontroleerd]`.
- **Wie:** zoals ASS-02; alleen in een eigen sessie (`assistent/api.mjs:126`).
- **Schermen:** geen scherm in het portaal.
- **Routes, functie of taak:** `POST /api/assistant/v1/sessions/:id/messages` (`assistent/api.mjs:124-136`); de keuze van de fixture in `kiesFixture` (`assistent/api.mjs:49-52`); het antwoord in `antwoordVoor` (`assistent/api.mjs:87-98`).
- **Regels:**
  - De body: `client_turn_id` (`turn_` plus 8 tot 100 tekens), `input` van soort `text` met 1 tot 2000 tekens, optioneel `context` met `device` en `ui_mode` (`assistent/api.mjs:18`, `assistent/api.mjs:40-44`).
  - Hooguit 30 berichten per minuut per sessie, daarboven 429 (`assistent/api.mjs:19`, `assistent/api.mjs:127-129`).
  - Dezelfde `client_turn_id` met dezelfde tekst geeft hetzelfde antwoord terug; met een andere tekst 409 (`assistent/api.mjs:131-132`).
  - De fixture is de eerste waarvan een trefwoord in de vraag staat (kleine letters), anders de terugval (`assistent/api.mjs:49-52`). De fixtures hebben de rollen Executive, Projecten, Communicatie en Techniek (`assistent/demo-fixtures.json`).
  - Een kaart met een voorstel krijgt een id `prp_…`, status `pending` en een vervaltijd; standaard 10 minuten, instelbaar met `ASSISTANT_PROPOSAL_TTL_MIN` (`assistent/api.mjs:90-96`, `assistent/api.mjs:58`, `assistent/api.mjs:199`).
- **Gegevens:** alleen in het geheugen (`beurten` per sessie en `voorstellen`, `assistent/api.mjs:59-60`).
- **Toets:** `assistent/toets.mjs:79` (fixtures), `assistent/toets.mjs:97` (replay), `assistent/toets.mjs:149` (rate limit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kiesFixture`, `antwoordVoor`, `BERICHT` | `assistent/api.mjs:49`, `assistent/api.mjs:87`, `assistent/api.mjs:40` |
| De fixtures | `assistent/demo-fixtures.json` |
