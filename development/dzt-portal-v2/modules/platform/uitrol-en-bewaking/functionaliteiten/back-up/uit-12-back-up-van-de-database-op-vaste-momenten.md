# UIT-12 Back-up van de database op vaste momenten

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server maakt zes keer per dag een dump van de database met `pg_dump`, controleert of die leesbaar is en zet hem in `backup/<JJJJ-MM-DD>/dzt_uren.dump`. Per dag blijft de laatste staan.
- **Stand in v1:** aan in productie; de taak staat in het blok dat niet draait als `UREN_PG` gezet is (`server.mjs:2261-2262`).
- **Wie:** geen gebruiker; de achtergrondtaak `backup`.
- **Schermen:** geen eigen scherm; de stand staat in Instellingen › Achtergrond (UIT-20).
- **Routes, functie of taak:** geen route; de taak `backup` (`server.mjs:2400-2406`); `maakBackup` en `doe` (`backup.mjs:70`, `backup.mjs:122-182`).
- **Regels:**
  - De vaste momenten zijn 03:30, 07:30, 11:30, 15:30, 19:30 en 23:30 Amsterdamse tijd (`backup.mjs:34`). De taak kijkt elke 60.000 ms (`server.mjs:2400`).
  - Er moet een back-up komen als de laatste van voor het laatste vaste moment is, dus ook later als de machine uit stond (`backup.mjs:37-42`).
  - Een mislukte poging telt het eerste uur als gedaan; daarna komt er een nieuwe poging. Een gelukte dump met een mislukte Drive-kopie telt ook als mislukt (`backup.mjs:46`, `backup.mjs:49`).
  - Eén tegelijk: een tweede aanroep krijgt dezelfde uitkomst (`backup.mjs:67-70`); de taak slaat over zolang er een bezig is (`server.mjs:2402`).
  - Tussen de momenten geeft de taak `wacht` terug, of `mislukt` als de laatste mislukte of de Drive-kopie fout ging (`server.mjs:2402`, `server.mjs:2405`).
  - Verbinding: de rol `dzt_uren_eigenaar` op `127.0.0.1:5432`, met het wachtwoord uit de geheimenstore (plek `postgres-eigenaar`) alleen via `PGPASSWORD` naar het kindproces (`backup.mjs:123`, `backup.mjs:138`).
  - Schijfruimte: nodig is twee keer de grootte van de vorige back-up, minstens 1 GB; is er minder, dan geen dump met de reden in `laatste.json`. Kan de vrije ruimte niet gelezen worden, dan gaat de back-up door (`backup.mjs:131-133`).
  - De dump is in custom format, zonder de schema's `personal_fit`, `personal_verbouwing` en `personal_groei` en zonder de data van de tabellen in `ZONDER_DATA` (`public.locatie_aanwezig`); tijdslimiet 10 minuten (`backup.mjs:28`, `backup.mjs:136-138`).
  - Controle: `pg_restore --list` moet minstens één regel `TABLE DATA public` geven, anders "dump zonder tabellen" (`backup.mjs:162-164`).
  - De dump staat eerst in `<dag>.bezig`; pas na de controle wisselt hij met de map van die dag. Faalt de wissel, dan blijft de eerdere van die dag staan (`backup.mjs:124`, `backup.mjs:55-61`, `backup.mjs:167`).
  - Snoeien gebeurt alleen na een geslaagde back-up: de 14 nieuwste dagmappen blijven (`backup.mjs:25`, `backup.mjs:50`, `backup.mjs:168`).
  - De uitkomst gaat naar `backup/laatste.json`, eerst ernaast geschreven en dan hernoemd; bij een fout staat er één regel van de melding, hooguit 200 tekens (`backup.mjs:169-180`).
  - Het pad van `pg_dump` is de vaste waarde `C:\Program Files\PostgreSQL\17\bin` (`backup.mjs:23`). De map is te verleggen met `UREN_BACKUP_MAP` (`backup.mjs:22`).
  - De map `backup/` staat in `.gitignore` (`.gitignore:3`).
- **Gegevens:** leest de hele database via `pg_dump`; schrijft geen tabellen; bestanden in `backup/`.
- **Toets:** `backup.mjs --toets` (in de keten, `package.json:18`): de momenten, zomertijd en wintertijd, de mislukte poging, de wissel met een open bestand, snoeien (`backup.mjs:301-343`); `toets.mjs:1511` (FUND-09: een echte back-up op het toetscluster).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De taak `backup` | `server.mjs:2400` |
| `MOMENTEN`, `laatsteMoment`, `moetNu`, `nachtTijd`, `driveFout` | `backup.mjs:34`, `backup.mjs:37`, `backup.mjs:42`, `backup.mjs:46`, `backup.mjs:49` |
| `maakBackup`, `doe`, `wissel`, `teSnoeien`, `laatsteBackup` | `backup.mjs:70`, `backup.mjs:122`, `backup.mjs:55`, `backup.mjs:50`, `backup.mjs:63` |
