# ASS-23 Command een blok laten tonen (scherm_toon)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude kiest een vast bouwblok met een id en params; Command toont het live. Het antwoord zegt `open: false` als de app niet openstaat.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (ASS-17).
- **Schermen:** Command (ASS-10, ASS-11).
- **Routes, functie of taak:** tool `scherm_toon` (`mcp-tools.mjs:78-88`) naar `POST /api/scherm` (ASS-09).
- **Regels:** de keuzelijst van blokken is `BLOK_NAMEN`, zonder `groei` en `leren` als de groeitools niet aan staan en zonder `financien` als die niet aan staan (`mcp-tools.mjs:46`, `mcp-tools.mjs:70`); op afstand dus zonder die drie. De params zijn vast en `strict` (`mcp-tools.mjs:86-87`). De beschrijving zegt het model geen eigen scherm te bouwen en geen inhoud te verzinnen (`mcp-tools.mjs:79-80`).
- **Gegevens:** geen.
- **Toets:** `scherm/toets.mjs:160` (gesprekstools tegen een nep-API), `scherm/toets.mjs:301` (guard).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `scherm_toon`, `BLOK_NAMEN` | `mcp-tools.mjs:78`, `mcp-tools.mjs:46` |
