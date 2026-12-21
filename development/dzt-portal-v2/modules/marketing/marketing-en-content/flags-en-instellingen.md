# Marketing en content: flags en instellingen

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `marketing` | Aan: Marketing bestaat voor de eigenaar, de leden en de rol `marketing`. Uit: voor niemand | false | `migraties/1160-marketing.sql:76-78`; `marketing/routes.mjs:19`, `marketing/routes.mjs:26` |
| `content` | Aan: de Content Hub bestaat voor de eigenaar. De ronde kijkt er niet naar | true | `migraties/1141-content.sql:26-28`; `content/routes.mjs:22`, `content/routes.mjs:39`, `server.mjs:661` |

## Omgevingsvariabelen

| Naam | Wat | Standaard | Vindplaats |
|---|---|---|---|
| `DZT_CONTENT` | Map voor de video's | `C:/dzt-content` | `content/routes.mjs:23` |
| `DZT_CONTENT_DEEL` | Grootte van een uploaddeel | 90 MB | `content/routes.mjs:24` |
| `DZT_FFMPEG` | Map met ffmpeg en ffprobe | `C:/dzt-tools/ffmpeg/bin` | `content/media.mjs:14` |
| `DZT_VIDEO_EDITOR` | Map van het losse gereedschap video-editor; gezet en aanwezig betekent lokaal uitschrijven | leeg | `content/media.mjs:65-67` |
| `DZT_VIDEO_MODEL` | Model voor lokaal uitschrijven | dat van `bewerk.py` | `content/media.mjs:72` |
| `UREN_PG` | Gezet: de ronde `content` draait niet | niet gezet | `server.mjs:2262` |

## Geheimen (alleen de naam)

| Naam | Waarvoor | Vindplaats |
|---|---|---|
| `openai` (in de kluis `uren-openai`) | Uitschrijven met de Whisper-API | `server.mjs:2312`, `sleutel-openai.mjs:1`, `geheimen.mjs:18` |
| `notion-lezen` | De import uit Notion | `scripts/marketing.mjs:11` |
| `google-drive` | De video's van Marketing in Drive | `drive.mjs:24`, `marketing/routes.mjs:59` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Velden van een post | titel 200, hook 500, tekst 6000, eerste comment 1500, opmerking 2000, notities 20000 tekens | `marketing/kern.mjs:14` |
| Waarschuwing LinkedIn | 3000 tekens | `marketing/kern.mjs:16`, `marketing/scherm.js:29` |
| Beeld | 5 MB, 10 per post, verkleind tot 1800 px | `marketing/kern.mjs:14`, `marketing/scherm.js:138` |
| Naam van een pilaar | 80 tekens | `marketing/routes.mjs:169` |
| Posts in `GET /api/marketing` | 500 | `marketing/routes.mjs:72` |
| Gepubliceerd in de agenda | 50 | `marketing/scherm.js:87` |
| Verversen van Marketing | hooguit eens per 30.000 ms | `marketing/scherm.js:284` |
| Lijst van video's in Drive in het geheugen | 300.000 ms | `marketing/routes.mjs:58` |
| Video | 4 GB; samen 10 GB aan originelen; hooguit 100 in de lijst | `content/routes.mjs:25-26`, `content/routes.mjs:51` |
| Titel van een video | 120 tekens | `content/routes.mjs:61`, `content/routes.mjs:75` |
| Knippen | hooguit 2000; woord hooguit 60 tekens; Engelse zin hooguit 400 tekens | `content/kern.mjs:139`, `content/kern.mjs:156`, `content/kern.mjs:186` |
| Knipvoorstel | stilte 0,6 s, rand 0,08 s, herpakker binnen 8 s, reeks van 3 woorden, restje 0,25 s | `content/kern.mjs:26`, `content/kern.mjs:58` |
| Ondertitels | hooguit 5 woorden of 2,2 s per regel; Engels hooguit 7 woorden; zin hooguit 30 woorden | `content/kern.mjs:83`, `content/kern.mjs:206`, `content/kern.mjs:172` |
| Formaten | 9x16 (1080x1920), 1x1 (1080x1080), 16x9 (1920x1080) | `content/kern.mjs:12` |
| Time-outs | ffmpeg 60 minuten, ffprobe 60 s, Whisper-API 10 minuten, lokaal uitschrijven drie uur, vertalen 4 minuten | `content/media.mjs:22`, `content/media.mjs:37`, `content/media.mjs:57`, `content/media.mjs:74`, `server.mjs:2313` |
| Verwijderen tijdens verwerking | geweigerd tot 30 minuten na de laatste wijziging | `content/routes.mjs:130-131` |
| Verversen van de Content Hub | 5000 ms (lijst, wachten), 4000 ms (vertaling), 8000 ms (renderen) | `content/scherm.js:78`, `content/scherm.js:151`, `content/scherm.js:274` |

## Op het toestel

Marketing bewaart niets op het toestel. De Content Hub zet een gedeelde video kort in de cache `dzt-gedeeld` (zie [offline en toestellen](offline-en-toestellen.md)).
