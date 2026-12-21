# WSC-20 Een botsing in de documentatie: Mijn versie of Hun versie

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wijzigde iemand anders een documentatieregel terwijl de eigen wijziging wachtte, dan vergelijkt de app per veld. Wat de ander niet aanraakte, past de app alsnog toe; waar allebei hetzelfde veld wijzigden, kiest de gebruiker per veld Mijn versie of Hun versie.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** het account dat de wijziging schreef.
- **Schermen:** Wacht op verbinding: per veld de twee waarden met de knoppen Mijn versie en Hun versie (`werk/scherm.js:171-175`).
- **Routes, functie of taak:** bij 409 op `PUT /api/projectdocrij/:id`: `herstel` haalt `GET /api/projectdoc/:project` (`werk/offline.js:325-340`); `beslis` (`werk/offline.js:65-74`); `naHerstel` (`werk/offline.js:110-113`); `kies` en `naKeuze` (`werk/offline.js:426-432`, `werk/offline.js:89-94`).
- **Regels:**
  - Per veld: al gelijk aan de server, dan niets; de server staat nog op de oude waarde, dan opnieuw toepassen; anders een botsing met beide waarden (`werk/offline.js:65-74`).
  - Het opnieuw toepassen gaat met een nieuwe sleutel en de `row_version` van de server. Tot dat lukt, blijft het oorspronkelijke item heel staan (`werk/offline.js:332-339`, `werk/offline.js:108-113`).
  - Bestaat de regel niet meer, of hoort het item bij geen project, dan wordt het mislukt met een uitleg (`werk/offline.js:326-328`).
  - Alles Hun versie: het item verdwijnt. Een Mijn versie: het item wordt weer een gewone wijziging met de waarde van de ander als basis en een nieuwe sleutel (`werk/offline.js:89-94`, `werk/offline.js:430`).
  - Een 409 op de andere vier soorten wordt mislukt met de reden (`werk/offline.js:357-361`).
- **Gegevens:** IndexedDB `uit` (stand `conflict`, `conflicten`), `kopie`.
- **Toets:** `werk/toets-offline.mjs:51-67`, `werk/toets-offline.mjs:86-100`.
- **Zekerheid:** `[gecontroleerd]`; regels 86-100 van de toets alleen op de kop gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herstel`, `beslis`, `naHerstel`, `naKeuze`, `kies` | `werk/offline.js:325`, `werk/offline.js:65`, `werk/offline.js:110`, `werk/offline.js:89`, `werk/offline.js:426` |
