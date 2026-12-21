# Notion-archief: gegevens

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `notion_archief` | Eén rij per pagina, databaserij of database uit Notion: `id` (uuid van Notion), `soort` (`page` of `data_source`), `ouder_soort`, `ouder_id`, `titel`, `props` (velden), `schema` (kolommen van een database), `blokken` (de inhoud onbewerkt, met kinderen), `tekst` (de inhoud als tekst), `commentaar` (opmerkingen), `url`, `gemaakt`, `bewerkt`, `gelezen_op`, `fout`. Index op `ouder_id` | `migraties/1211-notion-archief.sql:6-23` | geschreven en gelezen door `notion-archief/archiveer.mjs:104-148`; alleen gelezen door de imports in andere modules (zie [koppelingen](koppelingen.md)) |
| `notion_archief_bestand` | Eén rij per bestand van een rij uit het archief: `archief_id`, `waar` (`blok:<id>`, `veld:<naam>:<volgnummer>` of `omslag`), `naam`, `link` (alleen extern), `mime`, `bytes`, `grootte`, `fout`, `gelezen_op`; uniek op (`archief_id`, `waar`); weg met de rij uit het archief (`ON DELETE CASCADE`) | `migraties/1211-notion-archief.sql:25-37` | `notion-archief/archiveer.mjs:104`, `notion-archief/archiveer.mjs:133`, `notion-archief/archiveer.mjs:139-141`, `notion-archief/archiveer.mjs:164` |
| `schema_migratie` | Welke migraties zijn toegepast | buiten deze module (`db.mjs`) | gelezen in de toets (`notion-archief/toets.mjs:90`) |

Andere tabellen gebruikt de module niet: zoeken op `FROM` en `INTO` in `notion-archief/archiveer.mjs` geeft alleen deze twee
(`notion-archief/archiveer.mjs:104-105`, `notion-archief/archiveer.mjs:114`, `notion-archief/archiveer.mjs:126`,
`notion-archief/archiveer.mjs:133`, `notion-archief/archiveer.mjs:139`, `notion-archief/archiveer.mjs:146`,
`notion-archief/archiveer.mjs:162-165`).

## Eenheden en vaste afspraken

- `id` is het id van Notion in de vorm van een uuid met streepjes en in kleine letters (`notion-archief/archiveer.mjs:17`). Imports
  vergelijken soms met het id zonder streepjes (`migraties/1586-productdatabase.sql:99`).
- `gemaakt` en `bewerkt` zijn `created_time` en `last_edited_time` van Notion (`notion-archief/archiveer.mjs:117`,
  `notion-archief/archiveer.mjs:131`); `gelezen_op` is het moment van de laatste lezing of fout (`notion-archief/archiveer.mjs:116`,
  `notion-archief/archiveer.mjs:129`, `notion-archief/archiveer.mjs:147`).
- `props`, `schema`, `blokken` en `commentaar` zijn JSON zoals Notion ze geeft; `blokken` heeft per blok het extra veld `kinderen`
  (`notion-archief/archiveer.mjs:47`).
- `tekst` is leeg (`''`) bij een database en als de omzetting faalde (`migraties/1211-notion-archief.sql:15`,
  `notion-archief/archiveer.mjs:123`).
- `bytes` is leeg bij een extern bestand of bij een fout; `grootte` is dan ook leeg (`notion-archief/archiveer.mjs:141`,
  `migraties/1211-notion-archief.sql:32`).
- `fout` bij `notion_archief`: de code van de fout, hooguit 120 tekens (`notion-archief/archiveer.mjs:148`). `fout` bij
  `notion_archief_bestand`: `http_<status>`, `te_groot` of de naam van de fout, hooguit 60 tekens (`notion-archief/archiveer.mjs:87-90`,
  `notion-archief/archiveer.mjs:138`).
- Grootte van een bestand in bytes; de grens is 100 MB (`100 * 1024 * 1024`, `notion-archief/archiveer.mjs:16`).
