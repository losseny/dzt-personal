# Harvest en overstap: flags en instellingen

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Er is geen flag voor deze module. Wat de werking bepaalt:

| Sleutel of grens | Wat hij doet | Waarde | Vindplaats |
|---|---|---|---|
| Geheimen `harvest-token`, `harvest-account` | Zonder beide geen import, geen ronde `harvest-facturen` en geen client voor PO-regel en estimate-import; waarden niet overgenomen | in de kluis als `uren-harvest-token.dpapi` en `uren-harvest-account.dpapi` | `harvest.mjs:196`, `server.mjs:1755-1756`, `server.mjs:1957`, `scripts/harvest-afkoppelen.mjs:42` |
| `app.import` (instelling van de databasesessie) | Laat de eigenaar vergrendelde uren bijwerken | `aan` in de transactie | `harvest.mjs:69`, `migraties/007-rechten-runtime-rol.sql:23` |
| `--van` | Begindatum van de uren | standaard 1 januari van het huidige jaar | `harvest.mjs:193-194` |
| `--project` | Alleen uren van deze Harvest-projecten | lijst id's | `harvest.mjs:202-203` |
| `--facturen` | Alleen facturen | | `harvest.mjs:204` |
| `per_page` | Lengte van een pagina | 2000 | `harvest.mjs:56-63`, `harvest.mjs:176` |
| Tijdgrens per verzoek | | 30000 ms | `harvest.mjs:24` |
| Herhalen bij 429 | Wachten en opnieuw | 15000 ms, tot de vijfde poging | `harvest.mjs:27` |
| Duur van een uur | Daarbuiten overgeslagen | 1 tot en met 1440 minuten | `harvest.mjs:127` |
| `van` voor het archief | Vanaf welke factuurdatum de andere modules lezen | 1 januari van twee jaar terug | `server.mjs:1757` |
| Interval van de ronde | | `10 * 60e3` ms | `server.mjs:1986` |
| Voorbeelden per punt | | 10 | `overstap.mjs:17` |
| Regels om meteen in te vullen | | 40 | `overstap.mjs:17` |
| Factureerbare uren voor `klant_adres` en `klant_btw` | Vanaf | 1 januari 2026 | `overstap.mjs:26` |
| Factureerbare uren voor `tarief` | Laatste | 120 dagen | `overstap.mjs:36` |
| Grens voor `harvest` | Klaar als de laatste Harvest-datum op of na | 26 november 2026 | `overstap.mjs:54` |
| Venster voor `eigen_uren` | Laatste | 30 dagen | `overstap.mjs:53` |
| Nummers in `nummering` | Alleen cijfers, hooguit negen | | `overstap.mjs:62` |
| Instelling `bedrijf` | Velden naam, adres, kvk, btw_id, iban | | `overstap.mjs:8`, `overstap.mjs:19` |
| Instelling `bon_opslag` | Moet bestaan voor `doorbelasten` | | `overstap.mjs:57` |
| `geldig_vanaf` bij invullen van een tarief | | 1 januari 2026 | `app.js:2552` |

Op het toestel bewaart de module niets.
