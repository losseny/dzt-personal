# MKT-25 Het knipvoorstel

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het uitschrijven stelt de server knippen voor: stiltes, losse stopwoorden en herpakkers (een zin die opnieuw begint). Elke knip is een voorstel dat in de editor terug te zetten is.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). Een regel, geen model (`content/kern.mjs:5-6`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde maakt het voorstel (`content/routes.mjs:225`).
- **Schermen:** de rode labels in de editor (MKT-26).
- **Routes, functie of taak:** `knipvoorstel` (`content/kern.mjs:26-50`), `segmenten` (`content/kern.mjs:53-64`).
- **Regels:** een stilte is een gat van meer dan 0,6 s, geknipt met een rand van 0,08 s om elk woord (`content/kern.mjs:26`, `content/kern.mjs:30-34`). Stopwoorden staan in `STOPWOORDEN`; een deel ervan alleen als het los staat, met een gat van meer dan 0,25 s ervoor en erna (`content/kern.mjs:16-17`, `content/kern.mjs:36-41`). Een herpakker: dezelfde reeks van drie woorden die binnen 8 s opnieuw begint; de eerste poging gaat eruit (`content/kern.mjs:26`, `content/kern.mjs:42-48`). Een knip korter dan 0,05 s vervalt (`content/kern.mjs:28`). Wat overblijft rekent `segmenten` uit op een raster van 1/30 s, met restjes korter dan 0,25 s erbij weggeknipt (`content/kern.mjs:20`, `content/kern.mjs:53-64`). De redenen zijn `stilte`, `stopwoord`, `herpakker` en `hand` (`content/kern.mjs:13`).
- **Gegevens:** schrijft `content_item.knippen`.
- **Toets:** `content/toets.mjs:12-27`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `knipvoorstel`, `segmenten`, `raster`, `STOPWOORDEN`, `ALLEEN_LOS` | `content/kern.mjs:26`, `content/kern.mjs:53`, `content/kern.mjs:20`, `content/kern.mjs:16`, `content/kern.mjs:17` |
