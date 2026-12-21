# Declaraties: achtergrondtaken

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `declaratie-bundel` | regel (`achtergrond.mjs:47`) | `60 * 60e3` | `bundelRonde`: beoordelen (DEC-16), de dagmail (DEC-20), de stand en de bundel (DEC-21, DEC-22); logt alleen tellingen als er iets gebeurde | `server.mjs:2008-2014`, `declaraties/bundel.mjs:149-159` |

Geen andere taak in de bestanden van deze module. De inventaris noemt ook twee taken `bundel`: die in `server.mjs:2093` draait `bundelRonde` uit `meldingen/bundel.mjs` (`server.mjs:70`, `server.mjs:2094`) en die in `achtergrond.mjs:397` is een proef in `achtergrond.mjs` zelf. Geen van beide hoort bij deze module.

Het commando `node declaraties/bundel.mjs` is geen taak: het draait alleen als iemand het op de pc start (DEC-24, `declaraties/bundel.mjs:240`).
