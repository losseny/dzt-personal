# HAR-02 Harvest lezen: pagina's, wachten bij 429 en een tijdgrens

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één client voor de Harvest API v2 die met de persoonlijke token en het account-id leest, alle pagina's van een lijst ophaalt en bij te veel verzoeken even wacht.
- **Stand in v1:** aan; alleen bruikbaar met de sleutel (`harvest.mjs:196`, `server.mjs:1755-1756`).
- **Wie:** geen gebruikersrecht; de import, de ronde `harvest-facturen`, de PO-regel en de estimate-import maken de client aan (`harvest.mjs:201`, `server.mjs:1756`, `server.mjs:1958`, `server.mjs:923`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakHaal` (`harvest.mjs:18-32`), `alles` (`harvest.mjs:35-43`).
- **Regels:** het basisadres is `https://api.harvestapp.com/v2` (`harvest.mjs:16`). Elk verzoek stuurt de token als Bearer, het account-id en een vaste user-agent met een e-mailadres (`harvest.mjs:23`; adres niet overgenomen). Tijdgrens 30000 ms per verzoek (`harvest.mjs:24`). Bij status 429 wacht hij 15000 ms en probeert opnieuw, hooguit tot de vijfde poging; daarna gaat de fout door (`harvest.mjs:26-27`). Elke andere fout wordt `Harvest <status> op <pad>` (`harvest.mjs:28`). Standaard is de methode GET; met `body` stuurt hij JSON. Volgens het commentaar gebruikt alleen de PO-regel dat om een conceptfactuur te schrijven (`harvest.mjs:19-22`). `alles` volgt `links.next` tot die leeg is en voegt de lijsten onder de gegeven sleutel samen (`harvest.mjs:35-42`).
- **Gegevens:** geen tabel.
- **Toets:** paginering via `links.next` in de nep-Harvest (`toets.mjs:101-102`); het wachten bij 429 en de tijdgrens: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Of de PO-regel in productie naar Harvest schrijft, is `[onbekend]` (niet gelezen: `po/po.mjs`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakHaal`, `alles`, `BASIS` | `harvest.mjs:18`, `harvest.mjs:35`, `harvest.mjs:16` |
| Gebruikers van de client | `server.mjs:923`, `server.mjs:1756`, `server.mjs:1958`, `scripts/harvest-afkoppelen.mjs:27`, `po/po.mjs:23` |
