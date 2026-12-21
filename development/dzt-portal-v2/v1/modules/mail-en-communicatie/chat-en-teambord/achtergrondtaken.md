# Chat en teambord: achtergrondtaken

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md) en `achtergrond.mjs:47`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `teambord` | regel | `60e3` | Wist elke afgelopen modus; na een focus één push met alleen het aantal chatberichten (CHT-24). Logt alleen tellingen | `server.mjs:2130-2135`, `teambord/routes.mjs:215-241` |

De taak loopt via het register `elke` (`server.mjs:1740-1743`).

Geen achtergrondtaak maar wel automatisch:

- Het opruimen van berichten ouder dan een jaar loopt mee bij het schrijven van een bericht, hooguit eens per uur per proces (`chat/routes.mjs:294-299`; CHT-12).
- De trigger `chat_bericht_inbox` na elk nieuw bericht (`migraties/1207-chat-noemen.sql:6-21`; CHT-07, CHT-08).
- Een sessie van scherm delen verloopt bij het lezen van de stand (`chat/routes.mjs:53-56`; CHT-13).
- Op het toestel: het scherm Chat ververst elke 3000 ms (`werk/scherm.js:4462`), het teambord elke 30_000 ms (`portaal/portaal.js:1458`), de teller in het menu elke 60e3 ms (`dzt-schil.js:728`), de signalen van scherm delen elke 1000 ms (`werk/scherm.js:4740`).
