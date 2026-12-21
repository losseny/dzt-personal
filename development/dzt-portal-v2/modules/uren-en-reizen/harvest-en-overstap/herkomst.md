# Harvest en overstap: herkomst

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | Harvest uitfaseren; overstap op 1 januari 2027; Harvest maakt 2026 af, inclusief de facturen | `CLAUDE.md:36-39` (Besluiten van Dennie (12 oktober 2026)) |
| 12 oktober 2026 | `[onbekend]` | regel | Fase 1 gebouwd met een import uit Harvest; daarna een maand naast Harvest | `CLAUDE.md:52-53` (Fasen) |
| 12 oktober 2026 | `[onbekend]` | waarneming | De import las `access_role` in plaats van `access_roles`; migratie 008 herstelde de rollen | `CLAUDE.md:142-144`; `migraties/008-rollen-uit-harvest.sql:1-3` |
| 15 oktober 2026 | Dennie | besluit | Uren en Care van vóór 2027 factureert het portaal nooit; Harvest factureert 2026 | `CLAUDE.md:284-285` (Facturen); `docs/overstap-2027.md:52-56` |
| 27 oktober 2026 | Dennie | besluit | *"Liefst 1 jan alles dzt intern"* | `docs/overstap-2027.md:40` |
| 6 november 2026 | `[onbekend]` | regel | De PO-regel mag via de client een conceptfactuur schrijven | `harvest.mjs:19` |
| 23 november 2026 | Dennie | besluit | Het portaal is de bron: *"Harvest blijft niet de bron. Die kan je gewoon kopiëren"*; een bestaande klant of een bestaand project houdt zijn gegevens | `harvest.mjs:81-83`, `harvest.mjs:97-98` |
| 27 november 2026 | Dennie | gevraagd | *"we gaan vanaf morgen over dus dan moeten we de reeks goed hebben (dus factuurnummer) kan je in harvest de reeksen halen en de invoices importeren in portal?"*; daarop het archief en de doorlopende reeks | `migraties/1317-harvest-facturen.sql:1-6` |
| 27 november 2026 | Dennie | gezegd | *"maak je klaar om af te koppelen van harvest"*; op de vraag wanneer: *"Morgen"* | `scripts/harvest-afkoppelen.mjs:2` |
| 27 november 2026 | `[onbekend]` | regel | Een Harvest-factuur met hetzelfde nummer als een uitgegeven portaalfactuur telt alleen in het portaal | `harvest.mjs:212-213` |
| 28 november 2026 | `[onbekend]` | regel | Financiën, Facturen en Orders lezen uit het archief, niet meer live; kolom `ruw` | `migraties/1318-harvest-factuur-ruw.sql:1-2`; `server.mjs:1753-1754` |
| 28 november 2026 | `[onbekend]` | regel | Laatste import om 07:00 en daarna de sleutel weg | `scripts/harvest-afkoppelen.mjs:3-8`; `overstap.mjs:51` |
| 4 december 2026 | Dennie | gezegd | *"Je hoeft het in Harvest niet betaald te zetten, zet ze in het portaal gewoon op betaald."*; daarop de kolommen `portaal_betaald_*` | `migraties/1375-harvest-betaald-portaal.sql:1-3` (klantnaam en bedrag in de bron niet overgenomen) |

De datum waarop de overstapcheck is gebouwd, staat niet in `overstap.mjs` of `docs/overstap-2027.md` `[onbekend]`.
