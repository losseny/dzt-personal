# HAR-11 De ronde `harvest-facturen`

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak die elke tien minuten alle Harvest-facturen in het archief bijwerkt (HAR-10), zodat ook een factuur die nog in Harvest gemaakt wordt de nummerreeks van het portaal opschuift.
- **Stand in v1:** de taak bestaat alleen als de server bij de start de Harvest-sleutel kan lezen (`server.mjs:1755-1756`, `server.mjs:1986`). Na het afkoppelen (HAR-15) is er geen sleutel meer en start de taak niet. Of hij op het meetpunt in productie draait, is `[onbekend]`.
- **Wie:** de server.
- **Schermen:** geen eigen scherm; de taak staat met soort `regel` in de lijst van achtergrondtaken (`achtergrond.mjs:47`).
- **Routes, functie of taak:** `elke('harvest-facturen', 10 * 60e3, ...)` (`server.mjs:1986-1990`).
- **Regels:** interval `10 * 60e3` ms (`server.mjs:1986`). Roept `importeerFacturen` aan met de client van de server (`server.mjs:1987`). Het log bevat alleen tellingen: `facturen` en `hoogste` (`server.mjs:1984-1985`, `server.mjs:1988`). Geeft altijd `ok` terug; een fout gaat naar het raamwerk van `elke` (`server.mjs:1989`, `achtergrond.mjs:191`).
- **Gegevens:** schrijft `harvest_factuur`; leest `klant`.
- **Toets:** geen toets gevonden voor de ronde.
- **Zekerheid:** `[gecontroleerd]` voor de code; de stand in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De ronde, de sleutel | `server.mjs:1986`, `server.mjs:1755` |
| Soort in het raamwerk | `achtergrond.mjs:47` |
