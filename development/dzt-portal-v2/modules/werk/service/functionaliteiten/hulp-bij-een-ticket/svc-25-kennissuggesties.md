# SVC-25 Kennissuggesties bij een ticket

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naast een ticket hooguit drie procedures uit de kennisbank die passen bij de woorden in titel en omschrijving, met een link naar Learning. Een regel, geen AI.
- **Stand in v1:** achter `werk`, de flag `learning` (beginwaarde false) en `learning.kennis` (beginwaarde true); zonder die flags een lege lijst met `aan: false` (`werk/support.mjs:291`). `[gecontroleerd]`.
- **Wie:** wie het item ziet (`werk/support.mjs:290`).
- **Schermen:** het blok Uit de kennisbank in het detail (`werk/scherm.js:1068-1069`).
- **Routes, functie of taak:** `GET /api/werk/:id/kennis` (`werk/support.mjs:289-293`); `kennisVoor` (`werk/support.mjs:377-389`), ook gebruikt door Troubleshoot (vijf) en door Vraag DZT.
- **Regels:** hooguit 12 zoekwoorden van drie tekens of meer, zonder stopwoorden en losse getallen, elk als prefix met OF (`werk/support.mjs:390-399`). Niet de "Template:"-items, geen Snelantwoord of Beslisboom (`werk/support.mjs:384`). Volgorde: hoeveel zoekwoorden in de titel staan, dan een handleiding voor een storingsartikel, dan de full-text-rang (`werk/support.mjs:381-387`). Hooguit 8 (`werk/support.mjs:387`). Van het ticket gaan alleen titel en de eerste 1500 tekens van de omschrijving in de zoekvraag (`werk/support.mjs:292`).
- **Gegevens:** leest `kennis_item`.
- **Toets:** `werk/toets-a.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisVoor`, `kennisVraag`, `kennisWoorden`, `STOP` | `werk/support.mjs:377`, `werk/support.mjs:391`, `werk/support.mjs:396`, `werk/support.mjs:369` |
