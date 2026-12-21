# PRJ-26 Een taak openen op sleutel

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een sleutel als `PRO-48` omzetten naar de taak en zijn project, zodat een oude link de eigen taak opent.
- **Stand in v1:** aan achter de vlag `werk` (via `magStap`, `werk/projecten.mjs:238`).
- **Wie:** het team, wie de taak op zijn naam heeft (ook met `werk.eigen`), of een partner van het project (`werk/projecten.mjs:237-242`).
- **Schermen:** Werk, het openen van een sleutel (`werk/scherm.js:1001`); Claude met een sleutel (`urenmcp/mcp.mjs:240`).
- **Routes, functie of taak:** `GET /api/projectstappen` (met `?sleutel=`) (`werk/projecten.mjs:960-967`).
- **Regels:** de sleutel is 2 tot 5 hoofdletters, een streepje en 1 tot 6 cijfers, anders 400 (`werk/projecten.mjs:961-962`); onbekend of niet zichtbaar geeft 404 (`werk/projecten.mjs:964-965`). Het antwoord is alleen `id` en `project_id` (`werk/projecten.mjs:966`).
- **Gegevens:** leest `projectstap`.
- **Toets:** geen toets gevonden die deze route met een sleutel aanroept.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectstappen'`, `magStap` | `werk/projecten.mjs:960`, `werk/projecten.mjs:237` |
