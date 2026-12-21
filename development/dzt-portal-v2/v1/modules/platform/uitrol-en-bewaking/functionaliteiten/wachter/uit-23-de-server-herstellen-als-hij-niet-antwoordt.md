# UIT-23 De server herstellen als hij niet antwoordt

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de wachter draait als eigen geplande taak (UIT-01). Antwoordt `/api/health` lokaal twee keer niet, dan start hij de taak `DZT Uren`; komt de server dan niet op, dan start hij `herstart.mjs` zelf als los proces.
- **Stand in v1:** aan, als de taak `DZT Uren Wachter` geregistreerd is; de stand in productie is `[onbekend]`.
- **Wie:** geen gebruiker; de taak `DZT Uren Wachter`.
- **Schermen:** geen scherm; regels in `logs/wachter.log`.
- **Routes, functie of taak:** geen route; `ronde` (`wachter.mjs:364-375`). Het ritme van 5 minuten komt van de Windows-taak (`scripts/taak-uren.ps1:49`), niet uit `wachter.mjs`.
- **Regels:**
  - Lokaal ok is een 2xx-antwoord op `http://127.0.0.1:8096/api/health` binnen 8000 ms (`wachter.mjs:306`).
  - Twee keer proberen met 30.000 ms ertussen (`wachter.mjs:310`, `wachter.mjs:367`).
  - Stap 1: `schtasks /run /tn "DZT Uren"`, dan hooguit 60 seconden wachten in stappen van 5 seconden (`wachter.mjs:311-312`, `wachter.mjs:369-370`).
  - Stap 2: `node herstart.mjs` als los proces (`detached`), dan hooguit 90 seconden wachten (`wachter.mjs:373-374`).
  - Het log krijgt `server_weg` en daarna `hersteld` of `niet_hersteld`; de actie gaat mee in de meting en de mail (`wachter.mjs:368-374`).
  - Een fout van `schtasks` wordt gelogd als `schtasks_fout` en stopt de ronde niet (`wachter.mjs:311`).
  - De wachter staat niet achter het slot op productie; `herstart.mjs` dat hij start wel (`herstart.mjs:9`).
  - Staat het bestand `logs/wachter.pauze` er, dan doet de wachter niets (UIT-31).
- **Gegevens:** geen tabellen; `logs/wachter.log`.
- **Toets:** geen toets gevonden voor de ronde zelf; `wachter-toets.mjs` dekt alleen de pure delen (`wachter-toets.mjs:1`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ronde`, deel 1 | `wachter.mjs:364-375` |
| `lokaalOk`, `tweeKeer`, `taak`, `opTijd` | `wachter.mjs:306`, `wachter.mjs:310`, `wachter.mjs:311`, `wachter.mjs:312` |
