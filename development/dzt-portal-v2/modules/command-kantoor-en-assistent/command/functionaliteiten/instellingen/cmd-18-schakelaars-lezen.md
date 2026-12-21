# CMD-18 Schakelaars lezen

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een tabel van wat er op de server aan of uit staat, met per sleutel een toelichting. Alleen lezen: zetten gaat op de server
  met `npm run mail` of `npm run kantoor`.
- **Stand in v1:** aan.
- **Wie:** de eigenaar (`app.js:3131`).
- **Schermen:** `#instellingen/schakelaars` (`schakelaarsTab`, `app.js:3181-3189`).
- **Routes, functie of taak:** `GET /api/schakelaars` (`server.mjs`, regel 680 volgens [inventaris](../../../../../inventaris/routes/hoofdmap.md)).
- **Regels:** geeft de server 404, dan staat er "Komt na de volgende herstart van de server." (`app.js:3182-3183`). De tekst over hoe
  je zet, staat vast in het scherm (`app.js:3185`).
- **Gegevens:** via de route; de tabel `vlag` wordt niet door de pagina zelf gelezen `[onbekend]` welke tabel de route leest.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor het scherm.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schakelaarsTab` | `app.js:3181-3189` |
