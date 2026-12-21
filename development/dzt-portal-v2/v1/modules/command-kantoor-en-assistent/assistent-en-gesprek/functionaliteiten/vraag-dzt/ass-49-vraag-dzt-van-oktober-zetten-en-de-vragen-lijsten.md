# ASS-49 Vraag DZT van oktober zetten en de laatste vragen lijsten (beheerscript)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een commando op de pc waarmee de beheerder de oudere Vraag DZT van oktober (`kantoor/vraag.mjs`, instelling `vraag_team`) op `uit`, `schaduw` of `aan` zet, de stand toont of de laatste vijftig vragen uit de tabel `vraag` opsomt zonder hun tekst. Het script hoort bij die oudere Vraag DZT, niet bij `vraagdzt/`: het leest en schrijft alleen de sleutel `vraag_team` en de tabel `vraag` (`scripts/vraag.mjs:1`, `scripts/vraag.mjs:9`, `scripts/vraag.mjs:11`), terwijl `vraagdzt/` de sleutel `vraagdzt` en de tabel `vraagdzt_vraag` gebruikt (zie ASS-40 en ASS-41).
- **Stand in v1:** aan als commando: `npm run vraag` draait `node scripts/vraag.mjs` (`package.json:91`). De instelling `vraag_team` begint op `schaduw` (`migraties/1016-vraag.sql:21`) en migratie 1344 zet hem op `uit` (`migraties/1344-vraagdzt.sql:35`). De stand in productie op het meetpunt is `[onbekend]`.
- **Wie:** wie het commando op de pc kan draaien; het script opent de database met de rol `eigenaar` (`scripts/vraag.mjs:7`), dat is de databasegebruiker `dzt_uren_eigenaar` met het geheim `postgres-eigenaar` uit de store (`db.mjs:13`, `db.mjs:20-22`). Het script kent geen eigen controle op de persoon.
- **Schermen:** geen scherm. De tekst van de vragen staat volgens het kopcommentaar in de app (`scripts/vraag.mjs:3`); die route (`GET /api/vraag` in `kantoor/vraag.mjs`) hoort sinds 21 december 2026 ook bij deze module (ASS-50).
- **Routes, functie of taak:** geen route. Het commando `npm --prefix C:\dzt-uren run vraag -- <opdracht>` (`scripts/vraag.mjs:2-3`) met de opdrachten:
  - `stand` (standaard als er geen opdracht is): toont alleen de stand (`scripts/vraag.mjs:6`, `scripts/vraag.mjs:14`);
  - `uit`, `schaduw`, `aan`: schrijft `{ stand }` in `instelling` onder de sleutel `vraag_team` en toont daarna de stand (`scripts/vraag.mjs:9`, `scripts/vraag.mjs:14`);
  - `lijst`: toont de laatste vijftig rijen van `vraag` en daarna de stand (`scripts/vraag.mjs:10-12`, `scripts/vraag.mjs:14`).
- **Regels:**
  - Zetten is een upsert: bestaat de rij `vraag_team` niet, dan wordt hij gemaakt; bestaat hij, dan worden `waarde` en `gewijzigd` overschreven (`scripts/vraag.mjs:9`).
  - Het script zet de stand zonder voorwaarde: ook na migratie 1344 kan `aan` of `schaduw` weer gezet worden (`scripts/vraag.mjs:9`). Het kopcommentaar zegt dat `aan` pas mag na een akkoord (`scripts/vraag.mjs:2`); de code controleert dat niet. `[gecontroleerd]`
  - De lijst toont per vraag de tijd in `Europe/Amsterdam` (`YYYY-MM-DD HH24:MI`), het id, de rol, de stand, de code (zonder code: `ok`) en de lengte van vraag en antwoord (zonder antwoord: `-`); nooit de tekst zelf (`scripts/vraag.mjs:11-12`). Volgorde: nieuwste eerst, hooguit 50 (`scripts/vraag.mjs:11`).
  - Een onbekende opdracht geeft de regel `Gebruik: stand | uit | schaduw | aan | lijst` en exitcode 1; de stand wordt daarna toch getoond (`scripts/vraag.mjs:13-14`).
  - Zonder rij `vraag_team` toont het script de stand `uit` (`scripts/vraag.mjs:14`); de routes van `kantoor/vraag.mjs` lezen hem op dezelfde manier en geven bij `uit` 404 (`kantoor/vraag.mjs:109-110`).
  - Het script schrijft geen audit en geen log (`scripts/vraag.mjs:4-15`: er is geen aanroep van `audit`).
  - De databaseverbinding wordt altijd gesloten, ook bij een fout (`scripts/vraag.mjs:8`, `scripts/vraag.mjs:15`).
  - De tabel `vraag` heeft rijbeveiliging: lezen mag de vrager zelf of de eigenaar van Learning (`migraties/1016-vraag.sql:15-16`). Of de databaserol van de eigenaar daar buiten valt en dus alle rijen ziet, is in de gelezen code niet vastgesteld `[onbekend]`.
- **Gegevens:** schrijft en leest `instelling` (sleutel `vraag_team`); leest `vraag` (gemaakt in `migraties/1016-vraag.sql:4-13`).
- **Toets:** geen toets gevonden die het script aanroept. `kantoor/toets-vraag.mjs` zet `vraag_team` zelf met een query (`kantoor/toets-vraag.mjs:61`) en `vraagdzt/toets.mjs:46` toetst dat migratie 1344 de stand op `uit` zet.
- **Zekerheid:** `[gecontroleerd]` voor wat het script doet; de stand in productie en of het commando nog gebruikt wordt zijn `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht uit de argumenten | `scripts/vraag.mjs:6` |
| De verbinding met de rol `eigenaar` | `scripts/vraag.mjs:7`, `db.mjs:16-27` |
| Zetten van `vraag_team` | `scripts/vraag.mjs:9` |
| De lijst van de laatste vijftig | `scripts/vraag.mjs:10-12` |
| De stand tonen | `scripts/vraag.mjs:14` |
| Het npm-script | `package.json:91` |
| Waar `vraag_team` gelezen wordt | `kantoor/vraag.mjs:109-110` |
| De beginwaarde en het uitzetten | `migraties/1016-vraag.sql:21`, `migraties/1344-vraagdzt.sql:35` |
