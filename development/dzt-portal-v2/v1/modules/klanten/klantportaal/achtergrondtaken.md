# Klantportaal: achtergrondtaken

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft geen eigen taak met `elke(...)`: in `server.mjs` staat geen taak met een naam uit deze module (`server.mjs:1746-2315`, gezocht op de namen van de bestanden en tabellen). Twee dingen lopen wel buiten een verzoek om.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `opruimen` (van de module Achtergrond en AI) | regel | `3600e3` | Haalt verlopen rijen uit `sessie` en rijen ouder dan een dag uit `inlog_fout` | `server.mjs:2208`, `achtergrond.mjs:269-276`, `achtergrond.mjs:43` |
| `naCommit` | geen taak, na het antwoord | 20 keer per 250 ms | Wacht tot de reservering van een klantmail in de database staat en verstuurt dan | `klantportaal/login.mjs:124-134` |
| code-mail bij een linkakkoord | geen taak, na het antwoord | eenmalig | `setImmediate` na het antwoord van `api/accept` | `webofferte/webofferte.mjs:482` |
