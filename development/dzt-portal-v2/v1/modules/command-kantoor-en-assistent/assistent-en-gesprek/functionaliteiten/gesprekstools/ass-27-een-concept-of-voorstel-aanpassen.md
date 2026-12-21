# ASS-27 Een concept of voorstel aanpassen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude vervangt de tekst van een open Gmail-concept of van een voorstel. Een voorstel blijft een voorstel; Gmail wordt dan niet aangeroepen.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:381`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tool `concept_aanpassen` (`mcp-tools.mjs:172-190`): `GET /api/v1/concepten`, voor een voorstel `PATCH /api/v1/drafts/:id`, voor een concept `POST /api/v1/concepten/bewaar`.
- **Regels:** een privé voorstel of concept wordt geweigerd (`mcp-tools.mjs:181`, `mcp-tools.mjs:187`); een concept dat niet meer in Gmail staat geeft een fout (`mcp-tools.mjs:186`); tekst tot 20 000 tekens (`mcp-tools.mjs:175`).
- **Gegevens:** via DZT Mail.
- **Toets:** `scherm/toets.mjs:301` (guard); `voorstel-toets.mjs:155-159` (een voorstel aanpassen als agent; de route naar Gmail weigert de koppeling).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `concept_aanpassen` | `mcp-tools.mjs:172` |
