# ASS-22 Notities zoeken en schrijven

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt in de notities van het portaal (lijst met het begin, of één notitie volledig) en maakt een nieuwe notitie of vult een bestaande onderaan aan.
- **Stand in v1:** aan in de lokale koppeling; niet op afstand. `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal); privénotities van anderen zijn niet zichtbaar volgens de beschrijving (`mcp.mjs:249`).
- **Schermen:** geen scherm; een nieuwe notitie geeft een link naar `#notitie/<id>` (`mcp.mjs:267`).
- **Routes, functie of taak:** tools `notities_zoeken` (`mcp.mjs:247-256`; `GET /api/notities`, `GET /api/notities/:id`) en `notitie_schrijven` (`mcp.mjs:258-268`; `POST /api/notities`, `POST /api/notities/:id/aanvullen`).
- **Regels:** zoeken op woord (tot 200 tekens) of project; schrijven: tekst 1 tot 20 000 tekens, titel verplicht bij een nieuwe notitie, optioneel project en privé (`mcp.mjs:250-251`, `mcp.mjs:261-266`). Elke nieuwe notitie krijgt een eigen uuid (`mcp.mjs:266`).
- **Gegevens:** via de notitieroutes.
- **Toets:** geen toets gevonden die deze tools aanroept.
- **Zekerheid:** `[gecontroleerd]` voor de tools; het gedrag van de routes hoort bij Notities.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notities_zoeken`, `notitie_schrijven` | `mcp.mjs:247`, `mcp.mjs:258` |
