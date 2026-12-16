# Controle van de back-up van Neryx, 9 december 2026

- **Wat het is:** de uitkomst van taak 2 in [taken.md](taken.md) ("Nakijken of de back-up van Neryx loopt, en wie hem kan
  teruglezen"), en van de vier punten van Dennie (mail "Re: Neryx: zeven dingen die mogelijk fout gaan", 6 december 2026,
  08:42, thread `1a2488fcc75f078f`).
- **Wie:** Losseny voerde de opdrachten uit op de productieserver en op zijn Mac; Claude stelde ze op en las de uitvoer.
- **Wanneer:** woensdag 9 december 2026, tussen ongeveer 12:20 en 14:00.
- **Waarom dit bestand bestaat:** zodat vastligt wat er op 9 december 2026 is gevonden en bewezen, voordat er iets aan de
  back-up wordt veranderd.

## Stand

- **De nachtelijke back-up naar R2 heeft nooit gedraaid** [gecontroleerd]. Er is geen recente back-up buiten de server,
  behalve de handmatige dump van 9 december 2026 op de Mac van Losseny.
- **Een herstel werkt** [gecontroleerd]: de dump van 9 december 2026 is zonder fouten hersteld en klopt met prod.
- **Open:** de back-up naar R2 inrichten (bucket en token op het Cloudflare-account van DZT), een melding bij een fout, en
  opruimen op de server. Zie "Wat nog moet".

## Toegang

- Losseny logt sinds 9 december 2026 in op de productieserver (`administrator@100.64.0.2`, via Headscale) met **zijn eigen
  SSH-sleutel**. Hij gebruikte daarvoor eenmalig de sleutel van Amine om zijn eigen sleutel toe te voegen, en heeft daarna
  de sleutel van Amine van de server gehaald (gezegd door Losseny, 9 december 2026: *"sleutel van amine is eraf"*).
- De sleutel om de back-up te ontsleutelen staat op de Mac van Losseny (`~/.config/neryx-backup.key`, van 30 november 2026)
  [gecontroleerd: bestaat, en het herstel hieronder is ermee gelukt]. Of er een tweede kopie in de kluis staat: [onbekend].

## Wat er gevonden is (Gevonden, Claude, 9 december 2026, uit de uitvoer die Losseny plakte)

| Punt van Dennie | Gevonden |
|---|---|
| 1. Loopt de back-up? | **Nee.** `systemctl list-timers db-backup` geeft "0 timers listed"; `journalctl -u db-backup` geeft "No entries". In `~/backups/` staat `age-recipient.txt` (27 november 2026), maar **geen `r2.env`**: er is nooit een token voor R2 ingesteld. |
| 2. Is een herstel getest? | **Ja, op 9 december 2026, geslaagd** (zie hieronder). |
| 3. Melding bij een fout? | Nee; er is ook nog geen back-up die kan mislukken. |
| 4. Schijfruimte | 61 GB, 82% vol, 11 GB vrij. Docker: 18,4 GB aan images en 15,6 GB build cache is op te ruimen. De database is 4,5 GB. |

Verder in `~/backups/` op de server:

- **Oude kopieën van de database:** de nieuwste is `pre-remote-claude-2026-10-23.sql` (23 oktober 2026), daarnaast drie van
  oktober en drie van augustus 2026, elk ongeveer 1,1 GB. Ze staan op dezelfde schijf als de database, en met de rechten
  `-rw-r--r--`: **leesbaar voor elke gebruiker op de server**, terwijl er klantgegevens in staan.
- `headscale-JJJJ-MM-DD.tgz`: elke nacht om 03:40 een lokale back-up van Headscale (een andere back-up dan die van de
  database); die loopt wel [gecontroleerd: 25 november tot en met 9 december 2026].

Wat Amine op 25 november 2026 meldde ("dagelijkse back-up naar R2") klopt dus niet voor de database.

## De handmatige back-up en het herstel

**Versies op prod** [gecontroleerd]: container `live-db-1`, image `timescale/timescaledb:latest-pg16`, PostgreSQL 16.11,
TimescaleDB 2.25.2.

**Back-up** (op de Mac van Losseny, 9 december 2026, klaar om 13:18): `pg_dump -Fc` via SSH, direct versleuteld met `age`
met de publieke sleutel van de back-up. Op de server is niets opgeslagen of veranderd. Resultaat:
`~/neryx-db-2026-12-09.dump.age`, 492 MB. pg_dump waarschuwde over "circular foreign-key constraints" op `hypertable`,
`chunk` en `continuous_agg`: catalogustabellen van TimescaleDB (algemene kennis, niet gecontroleerd voor deze server); het
herstel hieronder liep zonder fouten.

**Herstel** (op de Mac van Losseny, 9 december 2026): in een lege container `timescale/timescaledb:2.25.2-pg16`, tussen
`timescaledb_pre_restore()` en `timescaledb_post_restore()`; ontsleuteld met `age -d` en direct doorgegeven aan
`pg_restore`, zonder ontsleuteld tussenbestand op schijf.

- **Fouten bij het herstel: 0.**
- **Alle 66 tabellen terug.** Exacte telling per tabel (`count(*)`) op het herstel en daarna op prod. Vaste tabellen gelijk
  (onder meer `sites` 11, `users` 8, `organizations` 5, `tickets` 7.443, `alerts` 9.313, `cameras` 237). Tabellen die
  doorlopen zijn op prod iets groter, omdat prod na de dump doorging:

| Tabel | Hersteld | Prod (later geteld) | Verschil |
|---|---|---|---|
| camera_statuses | 7.319.367 | 7.321.369 | +2.002 |
| log_entries | 4.433.092 | 4.436.661 | +3.569 |
| service_statuses | 1.498.910 | 1.499.142 | +232 |
| agent_events | 97.976 | 98.474 | +498 |
| raid_snapshots | 21.830 | 21.755 | **-75** |

- **Waarom `raid_snapshots` op prod kleiner is** (Gevonden, Claude, 9 december 2026) [gecontroleerd op prod]:
  `server/tasks/background.py` regel 280, in `ai_analysis_sweep`, verwijdert elk uur de snapshots ouder dan 7 dagen
  (`delete(RaidSnapshot).where(RaidSnapshot.collected_at < now - timedelta(days=7))`). Tussen de dump en de telling viel
  daar een ronde tussen die meer oude rijen weghaalde dan er nieuw bijkwamen.
  - Eerst gelezen in de lokale kopie van neryx (laatste wijziging van dat bestand: `d237e50`, 29 oktober 2026).
  - Daarna op prod nagekeken (Losseny voerde uit, 9 december 2026): de container `live-server-1` (image `live-server`,
    "Up 12 days") heeft dezelfde regel op regel 280-281 van `/app/server/tasks/background.py`.
  - De data klopt ermee: de oudste RAID-snapshot op prod was op dat moment 7 dagen en 16 minuten oud (2 december 2026,
    12:38 UTC); de nieuwste van 9 december 2026, 12:55 UTC. Iets boven de 7 dagen past bij een ronde die elk uur loopt.
  - Bijvangst: de testomgeving `sim-server-1` ("Up 4 months") heeft dezelfde regel, op regel 114-115 (oudere versie van
    het bestand).
- **De dump is 492 MB, de dumps van augustus 2026 waren ruim 1 GB;** door het herstel staat vast dat er geen data
  ontbreekt.

## Wat nog moet

- [x] Opruimen op de Mac (gedaan door Losseny op 9 december 2026; nagekeken door Claude: container, image en
      foutenbestand weg, dump op `-rw-------`): de testcontainer `neryx-hersteltest`, het image `timescale/timescaledb:2.25.2-pg16` en
      `~/hersteltest-fouten.txt`. **De dump `~/neryx-db-2026-12-09.dump.age` bewaren**, en `chmod 600` erop.
- [ ] Met Dennie: een R2-bucket en een token op het Cloudflare-account van DZT; daarna de back-up installeren volgens
      `infra/backup/README.md` in neryx (timer erop, eerste run met de hand, kijken of het object in R2 staat).
- [ ] Een melding naar support@ als de back-up mislukt of te oud is.
- [ ] De sleutel om te ontsleutelen in de kluis zetten (tweede kopie naast de Mac van Losseny).
- [ ] Pas als de back-up naar R2 werkt: de oude kopieën in `~/backups/` op de server op `600` zetten of weghalen, en de
      Docker-cache opruimen (een wijziging; eerst met Dennie).

## Logboek

- **9 december 2026** (Losseny voerde uit, Claude schreef): controle op prod, handmatige back-up, hersteltest geslaagd;
  verklaring voor `raid_snapshots` uit de code.
- **9 december 2026** (Losseny vroeg het voorbehoud na te gaan): de opruimregel voor `raid_snapshots` staat ook in de code
  die op prod draait (`live-server-1`), en de oudste snapshot is 7 dagen en 16 minuten oud; voorbehoud vervallen.
- **9 december 2026** (besluit Losseny: "verstuur"): de uitkomst gemaild aan Dennie, als antwoord in de draad "Neryx: zeven
  dingen die mogelijk fout gaan" (thread `1a2488fcc75f078f`), met de vraag om een R2-bucket en token op het
  Cloudflare-account van DZT. Wacht op Dennie.
- **9 december 2026** (gezegd door Losseny: *"mac ook opgeruimd"*): testcontainer, image en foutenbestand weg; de dump
  staat op `600` en blijft bewaard.
