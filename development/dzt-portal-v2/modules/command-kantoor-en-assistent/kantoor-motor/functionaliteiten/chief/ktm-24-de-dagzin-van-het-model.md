# KTM-24 De dagzin van het model

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een samenvatting van de dag in de toon van Chief, door het model op de achtergrond gemaakt en gekeurd; anders de zin uit code.
- **Stand in v1:** uit: de parameter `metDagzin` staat standaard op false (`kantoor/routes.mjs:46-47`, `kantoor/routes.mjs:50`) en `server.mjs` geeft hem niet mee (`server.mjs:603-605`). Alleen de toets zet hem aan. `[gecontroleerd]`
- **Wie:** de motor, voor de eigenaar.
- **Schermen:** geen; de zin zou in de opener staan (KTM-21).
- **Routes, functie of taak:** `maakDagzin` (`kantoor/routes.mjs:100-115`), aangeroepen vanuit `vulOpener` (`kantoor/routes.mjs:88`).
- **Regels:** alleen met `kantoor.motor` aan en een gelezen agenda, tussen 06:00 en 21:00, één tegelijk, hooguit `DAGZIN_MAX` = 6 per dag, een nieuwe pas `DAGZIN_RUST` = 30 minuten na de vorige of als de eigenaar naar zijn dag vroeg (`kantoor/routes.mjs:28`, `kantoor/routes.mjs:101-108`). Gekeurd met `keurZin` uit `vandaag/dag.mjs` (`kantoor/routes.mjs:111`). In het geheugen, niet in een tabel (`kantoor/routes.mjs:96-98`). Telt niet in de daglimiet.
- **Gegevens:** geen.
- **Toets:** `kantoor/toets.mjs:1720`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakDagzin`, `zinStand`, `metDagzin` | `kantoor/routes.mjs:100`, `kantoor/routes.mjs:98`, `kantoor/routes.mjs:50` |
