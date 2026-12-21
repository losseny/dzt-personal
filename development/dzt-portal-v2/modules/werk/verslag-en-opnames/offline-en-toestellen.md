# Verslag en opnames: offline en toestellen

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Twee toestellen buiten het portaal sturen naar deze module: de laptop met DZT Stem en de iPhone met de opdracht Idee. Het portaal zelf heeft voor deze module geen offline-deel in de browser.

## De laptop (DZT Stem)

| Wat | Waar | Vindplaats |
|---|---|---|
| Configuratie met adres, sneltoets en de versleutelde geheimen (sleutel, Cloudflare-token, OpenAI-sleutel) | `%APPDATA%\DZT Stem\config.json` | `stemnotitie/laptop/dzt_stem.py:29-30`, `stemnotitie/laptop/dzt_stem.py:212-222` |
| De wachtrij: één DPAPI-versleuteld bestand per notitie | `%APPDATA%\DZT Stem\wachtrij\<uuid>.bin` | `stemnotitie/laptop/dzt_stem.py:31`, `stemnotitie/laptop/dzt_stem.py:92-104` |
| De opname | alleen in het geheugen; nooit op schijf | `stemnotitie/laptop/dzt_stem.py:5`, `stemnotitie/laptop/dzt_stem.py:140-153`, `stemnotitie/laptop/dzt_stem.py:173-174` |
| Het lokale Whisper-model (als `spraak` `lokaal` is) | door faster-whisper bij de eerste notitie gedownload | `stemnotitie/laptop/dzt_stem.py:160-162`, `stemnotitie/laptop/LEESMIJ.md:40-42` |

- **Offline:** zonder verbinding met het portaal blijft de notitie in de wachtrij en gaat ze mee bij de volgende notitie, bij het starten of via Wachtrij versturen (`stemnotitie/laptop/dzt_stem.py:178-186`, `stemnotitie/laptop/dzt_stem.py:233`, `stemnotitie/laptop/dzt_stem.py:249`). Zonder verbinding met de Whisper-API is de opname weg (`stemnotitie/laptop/dzt_stem.py:169-172`).
- **Botsing:** dezelfde uuid nog eens geeft geen tweede notitie (`stemnotitie/routes.mjs:46-52`); een uuid van een ander toestel geeft 409, wat de laptop als een 4xx behandelt: bestand weg en "Niet aangenomen (409)" (`stemnotitie/laptop/dzt_stem.py:192-194`).
- **Ingetrokken:** 403; de notitie blijft in de wachtrij (`stemnotitie/laptop/dzt_stem.py:187-188`).
- **Platform:** Windows (DPAPI via `ctypes.windll`, `stemnotitie/laptop/dzt_stem.py:42-53`); Python 3.12 of nieuwer met `sounddevice`, `numpy`, `keyboard`, `pystray`, `pillow` volgens `stemnotitie/laptop/LEESMIJ.md:23-27` `[alleen documentatie]`.

## De iPhone (opdracht Idee)

- De opdracht staat niet in de repo; alleen de handleiding (`docs/idee-iphone.md:60-86`) `[alleen documentatie]`.
- Er is geen wachtrij op de iPhone in de code; de route antwoordt 202 zodra het bestand op schijf staat (`server.mjs:1455-1457`, `idee/routes.mjs:52-57`).

## De server

- Idee-opnames en transcripten wachten als bestand in `MAP` tot ze in Drive staan; een mislukte opname blijft daar (`idee/routes.mjs:9-10`, `idee/routes.mjs:75-97`).
