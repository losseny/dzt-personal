# MLN-22 Een werkblok van een todo, stap of leerstuk weghalen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt een werkblok weg dat hij op zijn klik voor een todo, stap of leerstuk zette. Een blok op een gesprek gaat via Ongedaan op de mailactie (MLN-30).
- **Stand in v1:** aan (`mail/planblok.mjs:550-558`). `[gecontroleerd]`.
- **Wie:** een actieve gebruiker met toestemming voor zijn agenda (`mail/planblok.mjs:553-554`).
- **Schermen:** de werklijst (MLK-40).
- **Routes, functie of taak:** `POST /api/v1/werkblok/weg` (`mail/routes.mjs:667`); `haalWerkblokWeg` (`mail/planblok.mjs:550-558`).
- **Regels:** alleen een markering van een todo, stap of leerstuk in de vaste vorm en een datum; anders 400 (`mail/planblok.mjs:551-552`). Alleen ons blok zolang het onveranderd is; anders 409 `al_aangepast` of 503 (`mail/planblok.mjs:549`, `mail/planblok.mjs:555-556`).
- **Gegevens:** geen tabel; de agenda via `potlood.weg`.
- **Toets:** `mail/toets.mjs:2575-2576`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `haalWerkblokWeg` | `mail/planblok.mjs:550` |
