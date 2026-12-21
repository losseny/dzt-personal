# SRV-35 CSV voor Excel maken

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een hulpfunctie die rijen omzet in een CSV die Excel in het Nederlands goed opent.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; aangeroepen door routes.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `csv(rijen)` (`server.mjs:446-453`), geëxporteerd uit `server.mjs`. Gebruikt door het overzicht van uren (`server.mjs:1628`) en meegegeven aan de routes van de Uren-app (`server.mjs:947`).
- **Regels:**
  - Scheidingsteken puntkomma, regeleinde `\r\n` en een BOM vooraan (`server.mjs:452`).
  - Een getal krijgt een decimale komma (`server.mjs:448`).
  - Een tekst die begint met `=`, `+`, `-`, `@`, een tab of een regelterugloop krijgt een apostrof ervoor; een getal niet (`server.mjs:449`).
  - Een cel met een aanhalingsteken, puntkomma of regeleinde komt tussen aanhalingstekens, met verdubbelde aanhalingstekens (`server.mjs:450`).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:445-450`.
- **Zekerheid:** `[gecontroleerd]`. Of andere modules een eigen CSV-functie hebben is niet nagegaan `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `csv` | `server.mjs:446` |
