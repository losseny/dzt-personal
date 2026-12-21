# Notion-archief: flags en instellingen

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Geen flags: de module leest geen `feature_flag` en roept `vlag` niet aan (`notion-archief/archiveer.mjs:1-167`). `[gecontroleerd]`

## Opties en geheimen

| Sleutel | Wat hij doet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `--alles` | Niets overslaan: elke pagina en database opnieuw lezen (bestanden die er al zijn blijven) | uit | `notion-archief/archiveer.mjs:160`, `notion-archief/archiveer.mjs:111` |
| `--toets` | Het startblok niet draaien | uit | `notion-archief/archiveer.mjs:154` |
| Geheim `notion-cc` | De Notion-sleutel van de ronde (waarde niet overgenomen) | n.v.t. | `notion-archief/archiveer.mjs:160` |
| Databaserol `eigenaar` | Verbinding als `dzt_uren_eigenaar` met het geheim `postgres-eigenaar`, of `UREN_PG_EIGENAAR` | n.v.t. | `notion-archief/archiveer.mjs:157`, `db.mjs:17`, `db.mjs:20` |

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Versie van de Notion-API | `2025-09-03` | `notion-archief/archiveer.mjs:16` |
| Grootste bestand | 100 MB (`100 * 1024 * 1024` bytes) | `notion-archief/archiveer.mjs:16` |
| Pogingen per vraag aan Notion | 6 | `notion-archief/archiveer.mjs:23` |
| Wachttijd per vraag aan Notion | 60 seconden | `notion-archief/archiveer.mjs:26` |
| Wachten na een netwerkfout | 2 seconden maal het nummer van de poging | `notion-archief/archiveer.mjs:28` |
| Wachten na 429 of 5xx | `retry-after`, anders 2 seconden maal het nummer van de poging | `notion-archief/archiveer.mjs:29` |
| Wachttijd per download | 300 seconden | `notion-archief/archiveer.mjs:86` |
| Bladzijde bij Notion | 100 items | `notion-archief/archiveer.mjs:43`, `notion-archief/archiveer.mjs:78`, `notion-archief/archiveer.mjs:99` |
| Voortgang in het log | elke 250 items | `notion-archief/archiveer.mjs:109` |
| Naam van een bestand | hooguit 300 tekens | `notion-archief/archiveer.mjs:56` |
| Reden van een fout | hooguit 120 tekens (pagina), 60 tekens (download) | `notion-archief/archiveer.mjs:148`, `notion-archief/archiveer.mjs:138` |

Op een toestel bewaart de module niets: er is geen scherm.
