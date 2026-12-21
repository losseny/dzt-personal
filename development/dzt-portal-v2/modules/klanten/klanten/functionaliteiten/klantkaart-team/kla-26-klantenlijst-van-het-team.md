# KLA-26 Klantenlijst van het team

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het portaal de actieve klanten met een actief project of open werk, met integrator, plaats, logo en het aantal open tickets en taken. Een stagiair ziet alleen de klanten waar hij zelf open werk heeft, zonder tellingen. Zoeken filtert op het toestel.
- **Stand in v1:** achter de flag `werk`: zonder die flag 404 (`klanten/team.mjs:66-69`, `klanten/team.mjs:92`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` alle klanten; `werk.eigen` (stagiair) alleen zijn eigen; nooit het agent-account (`klanten/team.mjs:7-8`, `klanten/team.mjs:67`, `klanten/team.mjs:102`). De rol stagiair mag de route op `app.` (`server.mjs:334`); de host van het portaal laat `werkklanten` toe (`server.mjs:250`).
- **Schermen:** portaal `/werk#klanten` (`klantenLijst`, `werk/scherm.js:689-703`), in de lade van Werk (`werk/scherm.js:4949-4950`). Via de teamkoppeling `klanten_lijst` (`urenmcp/mcp.mjs:1396`, `urenmcp/mcp.mjs:430-436`).
- **Routes, functie of taak:** `GET /api/werkklanten` (`klanten/team.mjs:91-107`).
- **Regels:** alleen actieve klanten met een actief project of een open ticket (`klanten/team.mjs:98`); open telt tickets die niet dicht zijn en projecttaken die niet klaar zijn, nooit werkitems van soort `taak` (`klanten/team.mjs:26-28`, `klanten/team.mjs:95-96`); voor een stagiair valt de telling weg (`klanten/team.mjs:104-105`); eigen werk is een open ticket of een projecttaak op zijn naam (`klanten/team.mjs:71-72`); plaats uit het profiel (`klanten/team.mjs:105`); `logo` is waar als de klant een gekoppeld profiel heeft (`klanten/team.mjs:105`). De teamkoppeling geeft hooguit 50 klanten (`urenmcp/mcp.mjs:435`).
- **Gegevens:** leest `klant`, `project`, `werkitem`, `projectstap`, `externe_ref` en de klantgegevens van KLA-10.
- **Toets:** `klanten/toets.mjs:481`, `klanten/toets.mjs:485`, `klanten/toets.mjs:493`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkklanten'`, `toegang`, `eigenKlanten` | `klanten/team.mjs:91`, `klanten/team.mjs:66`, `klanten/team.mjs:71` |
| `klantenLijst` | `werk/scherm.js:689` |
