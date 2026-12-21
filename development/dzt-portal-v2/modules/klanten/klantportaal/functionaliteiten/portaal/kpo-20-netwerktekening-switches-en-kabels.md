# KPO-20 Netwerktekening, switchpoorten en kabels

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op System een netwerktekening die het scherm zelf uit de kabellijst tekent (switches in het midden, servers en werkplekken links, de rest rechts, uplinks tussen switches), een poortenbord per switch en de tabel met kabels (van, naar, poort, soort, lengte, stand) met per kabel Request a change.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#system`: `netwerkLagen` en `netwerkTekening` (`klantportaal/scherm.js:543-598`), Switch en Cables (`klantportaal/scherm.js:644-670`).
- **Routes, functie of taak:** `GET /api/mijn`, deel kabels (`klantportaal/routes.mjs:358-362`).
- **Regels:** een switch is een apparaat waar een kabel met poort op aankomt, of een netwerkapparaat met een kabel (`klantportaal/scherm.js:545-546`); zonder switch geen tekening (`klantportaal/scherm.js:548`). Alleen gedocumenteerde verbindingen worden getekend (`klantportaal/scherm.js:534-537`, `klantportaal/scherm.js:650`). Een kabel naar een rack of punt zonder apparaat draagt de naam uit de kabellijst (`van_naam`, `naar_naam`) en het patchpaneel met poort (`klantportaal/routes.mjs:358-361`, `klantportaal/scherm.js:608-609`). Een geplande kabel heet Planned met de revisie (`klantportaal/scherm.js:669`). Het poortenbord heeft een veelvoud van 8 poorten, minstens 8 (`klantportaal/scherm.js:646`).
- **Gegevens:** leest `projectdoc_kabel`.
- **Toets:** `klantportaal/toets.mjs:343` (de kabels zelf); de tekening: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `netwerkLagen`, `netwerkTekening` | `klantportaal/scherm.js:543`, `klantportaal/scherm.js:560` |
| kabels in `GET /api/mijn` | `klantportaal/routes.mjs:360` |
