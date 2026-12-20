# ZOE-16 Een collega noemen met @voornaam

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem herkent in een tekst wie er met @voornaam wordt genoemd. De uitkomst is een lijst van accounts; de triggers en routes die een opmerking vastleggen, gebruiken die lijst om een melding van de soort `genoemd` te maken.
- **Stand in v1:** aan.
- **Wie:** het systeem; genoemd kunnen worden alle actieve accounts behalve de rol `agent` (`migraties/1224-noemen-begin.sql:7`).
- **Schermen:** geen eigen scherm. Het reactieveld in het venster van het belletje biedt namen aan na een @ ([ZOE-26](zoe-26-reageren-vanuit-een-melding.md)).
- **Routes, functie of taak:** de databasefunctie `inbox_genoemd(tekst)` (eerste versie `migraties/1080-inbox.sql:32-34`; geldende versie `migraties/1224-noemen-begin.sql:5-11`).
- **Regels:**
  - De functie zoekt in de tekst (in kleine letters) naar `@` gevolgd door letters (`migraties/1224-noemen-begin.sql:6`).
  - De voornaam van een account is het eerste woord van `gebruiker.naam`, in kleine letters (`migraties/1224-noemen-begin.sql:7`).
  - Eerst telt een volledige voornaam: elk account met die voornaam komt in de uitkomst (`migraties/1224-noemen-begin.sql:8`).
  - Is er geen account met precies die voornaam, dan telt een begin van minstens drie letters dat bij precies één account past (`migraties/1224-noemen-begin.sql:10-11`). Past het bij meer accounts of is het korter, dan niemand (`migraties/1224-noemen-begin.sql:3-4`).
  - De kop van de migratie noemt medewerkers bij naam als voorbeeld (`migraties/1224-noemen-begin.sql:1-4`; namen niet overgenomen).
  - De functie wordt ook rechtstreeks gebruikt door `werk/routes.mjs:614` en `werk/projecten.mjs:1011` om aan het scherm te melden wie er gemeld is.
- **Gegevens:** leest `gebruiker`.
- **Toets:** `inbox/toets.mjs` (regels 71-84).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inbox_genoemd` (geldende versie) | `migraties/1224-noemen-begin.sql:5-11` |
| `inbox_genoemd` (eerste versie) | `migraties/1080-inbox.sql:32-34` |
