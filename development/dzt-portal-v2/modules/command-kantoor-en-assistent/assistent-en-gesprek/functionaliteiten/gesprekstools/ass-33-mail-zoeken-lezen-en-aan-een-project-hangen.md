# ASS-33 Mail zoeken, lezen en aan een project hangen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt in de zakelijke mail van de eigenaar of geeft de gesprekken van een project of klant, leest een gesprek (nieuwste berichten, gekoppeld project, voorstel van de koppelregel) en hangt een gesprek aan een project of haalt het eraf, alleen op zijn woord.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:384`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `mail_zoeken` (`mcp-tools.mjs:283-290`; `GET /api/v1/koppeling/zoek`), `gesprek_lezen` (`mcp-tools.mjs:292-296`; `GET /api/v1/koppeling/gesprek/:id`), `gesprek_koppelen` (`mcp-tools.mjs:298-302`; `POST /api/v1/koppeling/gesprek/:id/project`).
- **Regels:** `mail_zoeken` vraagt `q` (2 tot 120 tekens), `project_id` of `klant_id` (`mcp-tools.mjs:286-288`); een gesprek-id is een uuid (`mcp-tools.mjs:295`, `mcp-tools.mjs:301`); `project_id: null` haalt het gesprek eraf (`mcp-tools.mjs:299-301`). Privé en niet gewogen gesprekken weigert de server volgens het commentaar (`mcp-tools.mjs:281-282`).
- **Gegevens:** via DZT Mail.
- **Toets:** geen toets gevonden die deze tools aanroept.
- **Zekerheid:** `[gecontroleerd]` voor de tools; de keuring van privé hoort bij de mailmodule.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mail_zoeken`, `gesprek_lezen`, `gesprek_koppelen` | `mcp-tools.mjs:283`, `mcp-tools.mjs:292`, `mcp-tools.mjs:298` |
