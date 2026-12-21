# Notion-archief: knelpunten

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. **Een onvolledige pagina blijft onvolledig.** Mislukt de omzetting naar tekst of het lezen van de opmerkingen, dan wordt de pagina
   opgeslagen met een lege `tekst` of `commentaar` en zonder `fout` (`notion-archief/archiveer.mjs:123`, `notion-archief/archiveer.mjs:125`,
   `notion-archief/archiveer.mjs:130`). De volgende ronde slaat haar over zolang ze in Notion niet verandert
   (`notion-archief/archiveer.mjs:111`). Alleen de telling `onvolledig` in het log laat het zien, niet welke pagina
   (`notion-archief/archiveer.mjs:106`, `notion-archief/archiveer.mjs:161`).
2. **Wat uit Notion verdwijnt, blijft in het archief.** De ronde verwijdert niets en markeert niets als weg (`notion-archief/archiveer.mjs:95-152`).
   Een pagina die in Notion is verwijderd of niet meer met de sleutel is gedeeld, is in het archief niet te onderscheiden van een
   pagina die niet veranderde. Hetzelfde geldt voor een bestand dat van een pagina is gehaald.
3. **Een bestand dat steeds mislukt, laat de pagina elke ronde opnieuw lezen.** Een pagina met een bestand met `fout` wordt nooit
   overgeslagen (`notion-archief/archiveer.mjs:104`, `notion-archief/archiveer.mjs:111`). Een bestand boven 100 MB (`te_groot`) of een
   link die blijvend een fout geeft, blijft een fout houden; de hele blokkenboom wordt dan elke ronde opnieuw gelezen en het bestand
   opnieuw geprobeerd (`notion-archief/archiveer.mjs:121`, `notion-archief/archiveer.mjs:133-138`). Zonder kop `content-length` wordt een
   te groot bestand eerst helemaal gedownload (`notion-archief/archiveer.mjs:88-90`). Of dit in productie voorkomt is `[onbekend]`.
4. **Bestanden staan als bytes in de database.** Tot 100 MB per bestand in `notion_archief_bestand.bytes` (`notion-archief/archiveer.mjs:16`,
   `migraties/1211-notion-archief.sql:32`). Die gaan mee in de dump van de back-up (`backup.mjs:136-137`). De omvang in productie is
   `[onbekend]`.
5. **De hele zoeklijst staat eerst in het geheugen.** Alle items worden verzameld voordat de eerste wordt verwerkt
   (`notion-archief/archiveer.mjs:96-102`); de links in velden en omslagen uit die lijst verlopen na een uur, wat de verse lezing
   nodig maakt (`notion-archief/archiveer.mjs:134-136`). Een fout in de zoeklijst breekt de ronde af zonder iets te schrijven
   (`notion-archief/archiveer.mjs:98-102`).
6. **Geen vaste ronde.** Het archief is zo vers als de laatste keer dat iemand het script met de hand startte
   (`notion-archief/archiveer.mjs:12`, `notion-archief/archiveer.mjs:154`). De imports van andere modules gaan uit van een vers archief
   (`CLAUDE.md:1978`, `CLAUDE.md:1998`), maar controleren dat niet (`ketens/ketens-db.mjs:66`, `klanten/crm-db.mjs:67`).
7. **Alles of niets bij de rechten.** De afscherming is op tabelniveau: wie de eigenaarsrol heeft, leest alle rijen, ook privé, HR en
   strategie (`migraties/1211-notion-archief.sql:4`, `migraties/1211-notion-archief.sql:39-43`). De imports van andere modules draaien met
   diezelfde rol (`bedrijf/bedrijf.mjs:57`, `klanten/crm-db.mjs:60`).
8. **De toets van de terugmigratie draait niet.** Het blok draait alleen als 1211 de laatste migratie is (`notion-archief/toets.mjs:90`);
   op het meetpunt zijn er latere migraties.
9. **Imports hangen aan vaste id's en veldnamen uit Notion.** `bedrijf/bedrijf.mjs:10` noemt vaste archiefpagina's;
   `migraties/1586-productdatabase.sql:99` koppelt op het id zonder streepjes en leest vaste veldnamen. Een andere vorm in het archief
   verandert de uitkomst van die imports `[onbekend]` in welke mate (de imports zijn niet gelezen).
