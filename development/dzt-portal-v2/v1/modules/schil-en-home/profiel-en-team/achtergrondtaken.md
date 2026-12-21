# Profiel en team: achtergrondtaken

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `seizoen-moeilijkheid` | AI (`achtergrond.mjs:40`) | `30 * 60e3` | Laat het model de moeilijkheid schatten van hooguit 25 open werkitems zonder moeilijkheid (PRF-29) | `server.mjs:1940-1943`, `seizoen/routes.mjs:86-105` |
| `seizoen-push` | regel (`achtergrond.mjs:47`) | `15 * 60e3` | De wekelijkse seizoensmelding; verstuurt, legt alleen vast of doet niets naar de stand van de flags (PRF-30) | `server.mjs:2122-2126`, `seizoen/push.mjs:27-62` |

Geen taak, wel op een klok in de browser: het dashboard ververst elke 30 seconden (`kantoorscherm/scherm.js:126`), het board elke 60 seconden (`kantoorscherm/board.js:38`), Wie is waar elke minuut (`portaal/portaal.js:1492-1497`).

Profiel, Je dag, de watchtower, de eigen stand en Wie is waar hebben geen achtergrondtaak. Het sein van een bron komt van buiten (PRF-23).
