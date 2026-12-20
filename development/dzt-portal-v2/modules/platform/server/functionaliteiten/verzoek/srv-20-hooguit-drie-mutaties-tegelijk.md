# SRV-20 Hooguit drie mutaties tegelijk

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de mutatielaag laat hooguit drie wijzigende verzoeken tegelijk lopen. De rest wacht in een rij op zijn beurt.
- **Stand in v1:** aan.
- **Wie:** elk wijzigend verzoek via `muteer`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `mutatieBeurt` en `mutatieKlaar` (`server.mjs:1124-1132`), aangeroepen in `muteer` (`server.mjs:1147`, `server.mjs:1169`).
- **Regels:**
  - De grens is het vaste getal 3 (`server.mjs:1127`).
  - Wachten duurt hooguit 60.000 ms; daarna gaat het verzoek uit de rij met 503 en de tekst dat het te druk is (`server.mjs:1125-1129`).
  - De beurt wordt gevraagd voor de transactie begint; wie geen beurt kreeg heeft niets geschreven (`server.mjs:1147`).
  - Een vrijgekomen beurt gaat direct naar de eerste wachtende (`server.mjs:1132`).
  - De teller is te lezen via `server.mutatiesBezig()` voor het afsluiten (`server.mjs:1675`).
- **Gegevens:** geen tabellen; de rij staat in het geheugen.
- **Toets:** het commentaar noemt `werk/toets-service.mjs` als de plek waar het probleem is gevonden (`server.mjs:1119`); niet gelezen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mutatieBeurt`, `mutatieKlaar` | `server.mjs:1127`, `server.mjs:1132` |
| Pool van de app | `server.mjs:1707`, `db.mjs:16-27` |
