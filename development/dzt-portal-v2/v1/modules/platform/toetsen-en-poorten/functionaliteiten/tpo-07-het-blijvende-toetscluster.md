# TPO-07 Het blijvende toetscluster aanmaken en starten

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** toetsen draaien tegen een eigen PostgreSQL-cluster op de computer, los van productie. Het cluster wordt één keer aangemaakt en daarna alleen gestart als het niet draait.
- **Stand in v1:** aan; elke aanroep van `toetsDatabase` begint ermee (`toetsdb.mjs:97`).
- **Wie:** elk script dat `toetsDatabase` aanroept. Geen rol of recht van het portaal.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functies `bereikbaar` en `zorgCluster` (`toetsdb.mjs:32-35`, `toetsdb.mjs:38-61`).
- **Regels:**
  - De programma's van PostgreSQL komen van een vast pad voor Windows met versie 17 (`toetsdb.mjs:25`); de namen eindigen op `.exe` (`toetsdb.mjs:54`, `toetsdb.mjs:56`, `toetsdb.mjs:122`).
  - De poort is `55433`, of de waarde van `UREN_TOETS_POORT` (`toetsdb.mjs:26`). De map is `C:\dzt-uren-toetscluster`, of de waarde van `UREN_TOETS_CLUSTER`; de gegevens staan in de submap `data` (`toetsdb.mjs:27-28`).
  - Bereikbaar is: binnen 2000 ms verbinden als `postgres` op `127.0.0.1` lukt (`toetsdb.mjs:33-34`). Is het cluster bereikbaar, dan gebeurt er verder niets (`toetsdb.mjs:39`).
  - Aanmaken en starten gaat achter een slot: de map `slot` in de clustermap. Lukt het aanmaken van die map niet, dan wacht het script telkens 500 ms en kijkt het of het cluster intussen bereikbaar is (`toetsdb.mjs:41`, `toetsdb.mjs:45-51`).
  - Het slot van een ander gaat weg na meer dan 120 pogingen als de maker niet meer leeft en na meer dan 1200 pogingen hoe dan ook (`toetsdb.mjs:44`, `toetsdb.mjs:48`). Het commentaar noemt dat 60 seconden en 10 minuten (`toetsdb.mjs:42-43`).
  - Bestaat `data/PG_VERSION` niet, dan draait `initdb` met de gebruiker `postgres`, `--auth=trust`, UTF8 en locale C (`toetsdb.mjs:54`).
  - Starten gaat met `pg_ctl start`, met de poort, `listen_addresses=127.0.0.1`, `max_connections=300` en het logbestand `log.txt` in de clustermap (`toetsdb.mjs:56`).
  - Daarna wacht het script hooguit 60 keer 500 ms. Is het cluster dan niet bereikbaar, dan volgt een fout die naar `log.txt` wijst (`toetsdb.mjs:58-59`).
  - Het slot gaat altijd weer weg (`toetsdb.mjs:60`).
  - Het cluster wordt door deze code nooit gestopt of verwijderd; in `toetsdb.mjs` staat geen aanroep van `pg_ctl stop`.
- **Gegevens:** geen tabellen van het portaal. Een cluster op schijf buiten de repo.
- **Toets:** geen eigen toets; elke toets met een database gebruikt het.
- **Zekerheid:** `[gecontroleerd]`. Niet uitgevoerd. Of het cluster op de computer van productie bestaat en draait is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `BIN`, `TOETS_POORT`, `MAP`, `DATA` | `toetsdb.mjs:25-28` |
| `bereikbaar` | `toetsdb.mjs:32-35` |
| `zorgCluster` | `toetsdb.mjs:38-61` |
