# ASS-25 Concepten lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de open Gmail-concepten van de eigenaar en de voorstellen die nog niet in Gmail staan, met ontvangers, onderwerp, tekst, het gesprek en waarom.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:381`).
- **Schermen:** geen scherm; tonen gaat met `scherm_toon` blok `concept`.
- **Routes, functie of taak:** tool `concepten_lezen` (`mcp-tools.mjs:122-135`; `GET /api/v1/concepten`).
- **Regels:** privé valt weg; verborgen concepten vallen weg; zonder Gmail-koppeling alleen de voorstellen; de tekst wordt op 4000 tekens afgekapt (`mcp-tools.mjs:130-134`).
- **Gegevens:** via DZT Mail.
- **Toets:** `scherm/toets.mjs:301` (guard); `voorstel-toets.mjs:138-153` (de koppeling als agent leest een voorstel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `concepten_lezen` | `mcp-tools.mjs:122` |
