# UIT-17 Lichte factuurback-up na Uitgeven

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een minuut nadat een factuur is uitgegeven maakt de server een kleine versleutelde dump van alleen de factuurtabellen in `backup/factuur/`.
- **Stand in v1:** aan in productie; niet aangesloten als `UREN_PG` gezet is (`server.mjs:1765`).
- **Wie:** geen gebruiker; aangeroepen na Uitgeven in de module Facturen (`facturen.mjs:548`).
- **Schermen:** geen scherm; één regel `factuur-backup ok ...` of `MISLUKT ...` in het serverlog (`backup.mjs:242`).
- **Routes, functie of taak:** geen route en geen taak in het register; `planFactuurBackup` (`backup.mjs:239-244`) en `factuurBackup` (`backup.mjs:245-263`).
- **Regels:**
  - Eén wekker tegelijk: meer uitgiftes binnen de wachttijd van 60.000 ms geven één dump (`backup.mjs:238-243`).
  - De tabellen zijn `factuur`, `factuur_regel` en `factuur_teller` (`backup.mjs:237`).
  - Zonder wachtwoordzin: geen dump, met de code `geen_wachtwoordzin` (`backup.mjs:248-249`).
  - De dump komt van `pg_dump` met `--table` per tabel; tijdslimiet 2 minuten (`backup.mjs:252-253`).
  - Het bestand heet `factuur-<datum>T<tijd>.dump.enc`; eerst `.bezig`, dan hernoemd (`backup.mjs:255-257`).
  - De 30 nieuwste blijven; alleen lokaal (`backup.mjs:245`, `backup.mjs:258-259`).
  - Bij een fout alleen de code of de soort, hooguit 40 tekens (`backup.mjs:261`).
  - De wekker staat in het geheugen; stopt het proces binnen de minuut, dan komt die dump niet.
- **Gegevens:** leest `factuur`, `factuur_regel`, `factuur_teller`.
- **Toets:** `toets.mjs:1562-1569` (alleen de factuurtabellen, versleuteld, terug te lezen; zonder zin geen dump).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `planFactuurBackup`, `factuurBackup`, `FACTUUR_TABELLEN` | `backup.mjs:239`, `backup.mjs:245`, `backup.mjs:237` |
| De aansluiting `naUitgeven` | `server.mjs:1765`, `server.mjs:927`, `facturen.mjs:548` |
