# Privé: achtergrondtaken

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `fit-coach` | regel | `60_000` | Een tik per minuut; alleen in de ochtend en de avond een Fit-push (PRV-08) | `server.mjs:2052`; soort `achtergrond.mjs:42` |
| `fit-agenda` | regel | `30 * 60_000` | De gekoppelde trainingen in de agenda waarnemen (PRV-09) | `server.mjs:2053-2057`; soort `achtergrond.mjs:42` |
| `groei-leren` | AI | `30 * 60e3` | De weekbatch van leerstukken; zelf hooguit eens per 20 uur na een gelukte batch (PRV-27) | `server.mjs:2242-2246`; soort `achtergrond.mjs:39` |
| `groei-rapport` | AI | `15 * 60e3` | Het week- en maandrapport en de push (PRV-28); een periode wordt geclaimd | `server.mjs:2249-2252`; soort `achtergrond.mjs:39`; `CLAIMT_PERIODE` `achtergrond.mjs:60` |

Opmerkingen:

- De stand van `groei-rapport` in Achtergrond: een lijst met uitkomsten per periode; de eerste die niets opleverde telt (`achtergrond.mjs:25`,
  `achtergrond.mjs:408-415`).
- Twee taken houden staat in het geheugen van het proces: de tijd van de laatste leerbatch (`groei/leren.mjs:465`) en "niets te melden" van
  de coach (`fit/coach.mjs:56`). Na een herstart is die weg.
- Alle vier lopen altijd mee; met de schakelaar uit geven ze `uit` of doen ze niets (`fit/coach.mjs:63`, `fit/coach.mjs:129`,
  `groei/leren.mjs:467`, `groei/rapport.mjs:222`).
