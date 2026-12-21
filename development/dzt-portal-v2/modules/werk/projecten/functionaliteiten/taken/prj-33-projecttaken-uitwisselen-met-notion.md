# PRJ-33 Projecttaken uitwisselen met Notion

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke projecttaak die gewijzigd is, gaat als pagina naar de Notion-database Projecttaken of werkt die bij; een weggehaalde taak krijgt daar Status Weg. Om de vijf rondes komen wijzigingen uit Notion terug; per veld wint de laatste wijziging en een nieuwe pagina bij een gekoppeld project wordt een taak.
- **Stand in v1:** achter de vlag `projecttaken.notion` (beginwaarde false, `migraties/1055-projecttaken-notion.sql:43`); daarnaast moet de Notion-sleutel `notion-cc` er zijn en een database in `projecttaak_notion.bron` staan (`server.mjs:2067-2071`).
- **Wie:** geen gebruiker; de achtergrondtaak. In de audit staat de eigenaar als actor bij een import of een weggehaalde taak (`werk/projecttaken.mjs:99`, `werk/projecttaken.mjs:283`).
- **Schermen:** geen scherm. Op de opdrachtregel `npm run werk -- taken stand|import|database|notion|aan|uit` (`scripts/werk.mjs:54-56`, `scripts/werk.mjs:125-150`).
- **Routes, functie of taak:** achtergrondtaak `projecttaken-notion` (`server.mjs:2065-2081`); `uitwisselen` (`werk/projecttaken.mjs:332-341`), `naarNotion` (`werk/projecttaken.mjs:170-202`), `uitNotion` (`werk/projecttaken.mjs:208-236`), `neemOver` (`werk/projecttaken.mjs:255-326`), `perVeld` (`werk/projecttaken.mjs:244-251`).
- **Regels:**
  - Elke minuut naar Notion, elke vijfde ronde ook terug; nooit twee tegelijk door een advisory lock (`server.mjs:2073-2078`, `werk/projecttaken.mjs:335`).
  - Naar Notion: hooguit 40 per ronde, de oudste eerst; een mislukte taak wacht oplopend (tot 60 minuten) via `notion_na` (`werk/projecttaken.mjs:149-153`, `werk/projecttaken.mjs:170`). Een pagina geldt alleen als weg als Notion zelf zegt dat hij in de prullenbak staat; een 404 is geen bewijs (`werk/projecttaken.mjs:155-163`). Een open taak waarvan de pagina weg is, wordt verwijderd; een klare blijft los van Notion (`werk/projecttaken.mjs:189-191`).
  - Uit Notion: de pagina's sinds de cursor min twee minuten (`werk/projecttaken.mjs:211`). Een echo wordt herkend aan een vingerafdruk van tekst, status, wie, datum, prioriteit, omschrijving en fase (`werk/projecttaken.mjs:121-127`, `werk/projecttaken.mjs:290`). Staat er in DZT een nieuwere wijziging klaar, dan wint DZT (`werk/projecttaken.mjs:280`, `werk/projecttaken.mjs:292`), anders per veld wat in Notion echt veranderde (`werk/projecttaken.mjs:293`). Een pagina zonder project of zonder tekst wordt overgeslagen (`werk/projecttaken.mjs:294-296`). Wie wordt herkend aan de naam; een onbekende naam laat de toewijzing staan (`werk/projecttaken.mjs:303-304`).
  - Een fout bij één pagina stopt de ronde niet; na drie mislukte rondes houdt die pagina de cursor niet meer vast. De teller staat in het geheugen (`werk/projecttaken.mjs:223-228`, `werk/projecttaken.mjs:238-239`).
  - In het log alleen tellingen (`server.mjs:2079-2080`).
- **Gegevens:** schrijft `projectstap` (de `notion_*`-kolommen, `nog_naar_notion`), `projectstap_weg`, `projecttaak_notion`, `audit_event`; leest `externe_ref`, `gebruiker`, `projectfase`, `project`, `klant`.
- **Toets:** `werk/toets.mjs:986-1180`.
- **Zekerheid:** `[gecontroleerd]`; of de vlag in productie aan staat is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitwisselen`, `naarNotion`, `uitNotion`, `neemOver`, `vingerafdruk` | `werk/projecttaken.mjs:332`, `werk/projecttaken.mjs:170`, `werk/projecttaken.mjs:208`, `werk/projecttaken.mjs:255`, `werk/projecttaken.mjs:126` |
| `elke('projecttaken-notion', …)` | `server.mjs:2075` |
| `NOTION_SCHEMA`, `eigenschappen` | `werk/projecttaken.mjs:42`, `werk/projecttaken.mjs:137` |
