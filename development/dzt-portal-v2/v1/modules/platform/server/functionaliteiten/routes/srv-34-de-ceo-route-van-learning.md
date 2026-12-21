# SRV-34 De CEO-route van Learning

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één leesroute die twee andere routes in het proces aanroept en hun uitkomst combineert voor Learning. De inhoud hoort bij Learning en Groei en is hier niet beschreven.
- **Stand in v1:** achter de vlag `LEARNING_VLAG` (`server.mjs:1033`); de beginwaarde staat bij module learning.
- **Wie:** niet de koppeling; verder bepalen de aangeroepen routes wie mag (`server.mjs:1033-1035`).
- **Schermen:** Learning (niet gelezen).
- **Routes, functie of taak:** `GET /api/learningceo` (`server.mjs:1032-1036`).
- **Regels:** met de vlag uit of voor de koppeling 404 (`server.mjs:1033`). Roept `GET /api/leren` aan en zet de uitkomst om met `ceoReis`; roept `GET /api/groei` aan en zet die om met `ceoRoadmap`; mislukt de tweede, dan is `roadmap` leeg (`server.mjs:1035`).
- **Gegevens:** leest `feature_flag`; de rest via de aangeroepen routes.
- **Toets:** `learning/toets.mjs` (module learning; niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de route zelf.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningceo'` | `server.mjs:1032` |
| `ceoReis`, `ceoRoadmap` | `learning/ceo.mjs` (import op `server.mjs:92`) |
