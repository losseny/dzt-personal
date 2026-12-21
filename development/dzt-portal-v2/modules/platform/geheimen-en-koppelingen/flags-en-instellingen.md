# Geheimen en koppelingen: flags en instellingen

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `crm.postgres` | Aan: `leesNotionBron` met een `db` en `POST /api/koppelen` lezen Klanten en Projecten uit PostgreSQL en hebben geen Notion-sleutel nodig. Uit: lezen bij Notion. De vlag hoort bij de module klanten | `false` | `migraties/1216-crm.sql:21`; gebruik in `koppeling.mjs:44`, `koppeling.mjs:95-96` |

De module heeft geen vlag van zichzelf.

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Naam van een geheim | patroon `^[a-z0-9][a-z0-9-]{0,63}$` na het voorvoegsel `uren-` | `geheimen.mjs:18-19` |
| Timeout van PowerShell | 30.000 ms | `geheimen.mjs:27` |
| Ontsleuteld geheim in het geheugen | 5 minuten (`GEHEUGEN_MS`) en alleen bij gelijke wijzigingstijd | `geheimen.mjs:55`, `geheimen.mjs:63` |
| Versie van de Notion-API | `2025-09-03` | `koppeling.mjs:17` |
| Pagina's per bron | hooguit 50 van elk 100 rijen | `koppeling.mjs:47`, `koppeling.mjs:51` |
| Timeout per aanvraag bij Notion | 30.000 ms | `koppeling.mjs:49` |
| Wachten bij 429 | `retry-after` of 2 seconden, hooguit 30 seconden; na meer dan tien keer een fout | `koppeling.mjs:54-55` |
| Pauze tussen pagina's | 350 ms (`tempoMs`) | `koppeling.mjs:43`, `koppeling.mjs:64` |
| Lengte van een titel | afgekapt op 300 tekens | `koppeling.mjs:32` |
| Wachten op de toestemming van Google | 300.000 ms | `drive.mjs:48` |
| Timeout bij het vragen van een token | 20.000 ms | `drive.mjs:70` |
| Token in het geheugen | `expires_in` of 3600 seconden, min 300 seconden | `drive.mjs:73` |
| Timeout per aanvraag bij Drive | 120.000 ms | `drive.mjs:81`, `drive.mjs:117`, `drive.mjs:127` |
| Herhalen bij een tijdelijke fout | twee keer, na 1000 en 3000 ms | `drive.mjs:79`, `drive.mjs:83` |
| Rijen per pagina bij Drive | 1000 | `drive.mjs:138`, `drive.mjs:152`, `drive.mjs:191` |
| Diepte van een mappad | hooguit tien niveaus | `drive.mjs:145` |
| Back-ups op Drive | alles van de laatste 48 uur en daarna per dag één, samen 30 dagen | `drive.mjs:161` |
| Codekopieën op Drive | 14 verschillende namen | `drive.mjs:189` |
| Timeout bij het ophalen van een back-up | 1.800.000 ms naar schijf, anders 300.000 ms | `drive.mjs:202` |
| Wachtwoordzin van de back-up | minstens 16 tekens | `sleutel-backup.mjs:19` |
| Vorm van de sleutel van OpenAI | `^sk-[A-Za-z0-9_-]{20,}$` | `sleutel-openai.mjs:11` |
| Vorm van de sleutel van Google Routes | `^AIza[0-9A-Za-z_-]{35}$` | `sleutel-routes.mjs:18` |
| Lengte van het geheim van de MCP op afstand | 32 willekeurige bytes, als `base64url` | `scripts/sleutel-mcp.mjs:11` |
| Vervangen van het geheim van de MCP op afstand | alleen met `--nieuw` | `scripts/sleutel-mcp.mjs:7-8` |
| Vorm van het Client-ID | eindigt op `.apps.googleusercontent.com` | `sleutel-drive.mjs:17` |

## Vaste namen en adressen

| Wat | Waarde | Vindplaats |
|---|---|---|
| De naam van de map voor de back-up in Drive | `MAPNAAM` | `drive.mjs:23` |
| De id's van de drie bronnen in Notion | `NOTION_BRONNEN` (id's niet overgenomen) | `koppeling.mjs:18-22` |
| Omgevingsvariabelen voor de map van de store | `LOCALAPPDATA`, `USERPROFILE` | `geheimen.mjs:15` |
| Het npm-commando per geheim in een foutmelding | `HINT` | `drive.mjs:62` |

## Op het toestel

De module bewaart niets op het toestel van een gebruiker. De ontsleutelde geheimen en de toegangstokens staan in het geheugen van het serverproces (`geheimen.mjs:56`, `drive.mjs:61`).
