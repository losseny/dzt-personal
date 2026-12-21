# HRO-12 Een map vullen of punten overzetten met een script

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee scripts op de opdrachtregel. `scripts/hr-vul.mjs` vult een HR-map uit een JSON-bestand. `scripts/hr-plusmin.mjs` zet bestaande items over naar de mappen plus en min.
- **Stand in v1:** aan; beide doen zonder `--echt` een droogloop (`scripts/hr-vul.mjs:8`, `scripts/hr-vul.mjs:27`, `scripts/hr-plusmin.mjs:7`, `scripts/hr-plusmin.mjs:29`).
- **Wie:** wie de scripts op de server draait; ze praten met de lokale server op 127.0.0.1, die volgens het commentaar de eigenaar is (`scripts/hr-vul.mjs:3`, `scripts/hr-vul.mjs:15`, `scripts/hr-plusmin.mjs:3`, `scripts/hr-plusmin.mjs:8`). Hoe de server 127.0.0.1 als eigenaar ziet, is niet gelezen `[onbekend]`.
- **Schermen:** geen.
- **Routes, functie of taak:** `GET /api/hr`, `POST /api/hr`, `POST /api/hr/:id/item` (`hr-vul`); `GET /api/hr`, `GET /api/hr/:id`, `PUT /api/hritem/:id` (`hr-plusmin`).
- **Regels:**
  - `hr-vul`: eerst de vorm van het bestand controleren (`scripts/hr-vul.mjs:11-14`); een bestaande map hergebruiken op account of naam (`scripts/hr-vul.mjs:25`); elk item krijgt een vaste `opdracht_id` uit map, titel en datum, zodat nog eens draaien geen dubbele items maakt (`scripts/hr-vul.mjs:22`, `scripts/hr-vul.mjs:33`); bron `claude` (`scripts/hr-vul.mjs:33`); een fout per item stopt de rest niet (`scripts/hr-vul.mjs:30-35`); in de uitvoer alleen aantallen (`scripts/hr-vul.mjs:37`).
  - `hr-plusmin`: vanzelf elk item waarvan de titel begint met "Minpunt:" of "Pluspunt:" (het voorvoegsel gaat eraf); met `--min` en `--plus` losse items op id (`scripts/hr-plusmin.mjs:6-7`, `scripts/hr-plusmin.mjs:15`, `scripts/hr-plusmin.mjs:18-25`); schrijven met `row_version` en bron `claude` (`scripts/hr-plusmin.mjs:31`); in de uitvoer alleen ids (`scripts/hr-plusmin.mjs:26`).
  - De poort staat standaard op 8096, of `UREN_POORT` (`scripts/hr-vul.mjs:15`, `scripts/hr-plusmin.mjs:8`).
- **Gegevens:** via de routes `hr_medewerker` en `hr_item`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de scripts; of en wanneer ze zijn gedraaid is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uuid` (vaste `opdracht_id`), `VOOR` | `scripts/hr-vul.mjs:22`, `scripts/hr-plusmin.mjs:15` |
