# SVC-51 Melding na 30 dagen in de pool

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pooltaak die 30 dagen niet is opgepakt, geeft de aanvrager één melding in het belletje: "30 dagen in de stagepool: nog nodig?".
- **Stand in v1:** als SVC-49. `[gecontroleerd]`.
- **Wie:** de aanvrager, als hij nog actief is (`werk/stagepool.mjs:54`).
- **Schermen:** het belletje (inbox).
- **Routes, functie of taak:** taak `werk-stagepool`, elke `3600e3` ms, niet voor 07:00 (`server.mjs:2167-2172`); `poolRonde` (`werk/stagepool.mjs:55-62`).
- **Regels:** open pooltaken zonder eigenaar in Backlog, ouder dan 30 dagen en nog niet gemeld; `pool_gemeld` wordt gezet, dus één keer per keer in de pool (`werk/stagepool.mjs:57-58`).
- **Gegevens:** schrijft `werkitem` (`pool_gemeld`), `inbox`.
- **Toets:** `werk/toets-stagepool.mjs` (de melding na 30 dagen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poolRonde` | `werk/stagepool.mjs:55` |
| taak | `server.mjs:2167` |
