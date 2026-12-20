# UIT-19 Herstelproef in een wegwerpcluster

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `herstelproef.mjs` zet een back-up terug in een tijdelijk PostgreSQL-cluster (nooit over de echte database) en controleert of de inhoud bruikbaar is. De uitkomst is een lijst regels met `ok` of `FAIL` en de zin `HERSTEL BRUIKBAAR` of `HERSTEL NIET IN ORDE`.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft; niet achter het slot op productie (geen `eisProductie` in `herstelproef.mjs`). `npm run herstelproef` begint met `backup.mjs --nu`, dat wel achter het slot staat.
- **Schermen:** geen scherm; `npm run herstelproef`, `npm run herstelproef:drive`, `node herstelproef.mjs --bestand <dump of .enc>` (`package.json:41-42`, `herstelproef.mjs:9-11`).
- **Routes, functie of taak:** geen route; `herstel` (`herstelproef.mjs:28-120`) en het blok voor de opdrachtregel (`herstelproef.mjs:122-161`).
- **Regels:**
  - Welk bestand: `--bestand`; of met `--drive` de nieuwste kopie van Drive, als stream naar een tijdelijke map die bij het einde weggaat; of anders de dump in de nieuwste dagmap (`herstelproef.mjs:123-143`).
  - Een bestand op `.enc` wordt eerst ontsleuteld; de zin komt uit de geheimenstore of wordt gevraagd (`herstelproef.mjs:38-42`, `herstelproef.mjs:145-152`).
  - Het cluster: `initdb` in een tijdelijke map, gestart op een vrije poort op `127.0.0.1`; na afloop gestopt en gewist. Met `bestaand` (gebruikt door toetsen) komt er een eigen database in een al draaiend cluster die daarna wordt weggegooid (`herstelproef.mjs:29-32`, `herstelproef.mjs:43-47`, `herstelproef.mjs:116-118`).
  - Terugzetten met `pg_restore --no-owner --no-privileges --exit-on-error` (`herstelproef.mjs:49`).
  - Controles: de tabellen in `public` met hun aantallen (`herstelproef.mjs:55-58`); het hoogste nummer in `schema_migratie` is het laatste migratiebestand (`herstelproef.mjs:59-61`); bij elke rij in `offerte_versie` is de sha256 van de PDF gelijk aan `pdf_sha256` (`herstelproef.mjs:62-65`); tokens in `gmail_connections` staan als envelope `v1` en zijn te openen met de mailsleutel van nu (`herstelproef.mjs:68-80`); wachtwoorden in `projectdoc` zijn te openen met dezelfde sleutel (`herstelproef.mjs:82-92`); elk concept in `mail_drafts` heeft zijn huidige revisie in `mail_draft_revisions` (`herstelproef.mjs:93-97`).
  - Is de mailsleutel niet leesbaar: bij tokens een regel "let op" zonder fout, bij documentatiewachtwoorden een fout (`herstelproef.mjs:79`, `herstelproef.mjs:91`).
  - Is de bron bereikbaar (het wachtwoord van de eigenaar-rol staat in de store), dan worden de aantallen per tabel vergeleken met de echte database, behalve de tabellen in `ZONDER_DATA`. Een verschil is een fout, met de aantekening dat het nieuwer werk kan zijn (`herstelproef.mjs:98-109`, `herstelproef.mjs:153-155`).
  - De eigen dumps van de privéschema's (UIT-14) worden niet teruggezet of gecontroleerd; de proef neemt alleen één bestand (`herstelproef.mjs:142`).
  - Exitcode 0 alleen bij een bruikbaar herstel (`herstelproef.mjs:160`).
- **Gegevens:** leest `schema_migratie`, `offerte_versie`, `gmail_connections`, `projectdoc`, `mail_drafts`, `mail_draft_revisions` en telt alle tabellen in `public`, in het wegwerpcluster en in de bron.
- **Toets:** `toets.mjs:1511` (FUND-09, roept `herstel` aan); `locatie/toets.mjs:386`.
- **Zekerheid:** `[gecontroleerd]`; `drive.haalNieuwste` en `mail/gmail/crypto.mjs` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herstel` | `herstelproef.mjs:28` |
| De opdrachtregel (`--bestand`, `--drive`) | `herstelproef.mjs:122-161` |
| `vrijePoort`, `haalNieuwste`, `ZONDER_DATA` | `hulp.mjs:64`, `drive.mjs:199`, `backup.mjs:28` |
