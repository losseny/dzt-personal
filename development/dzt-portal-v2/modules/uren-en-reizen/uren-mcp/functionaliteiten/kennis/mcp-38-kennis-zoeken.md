# MCP-38 kennis_zoeken: zoeken in de kennisbank

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt procedures in de kennisbank op een beschrijving in gewone woorden. De beste artikelen komen eerst, met een score en de reden. Met een id komt het hele artikel.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.kennis` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_zoeken` (`urenmcp/mcp.mjs:1295-1301`), functie `kennisZoeken` (`urenmcp/mcp.mjs:914-926`), `zoekKennis` (`urenmcp/kenniszoek.mjs:95-127`); roept `GET /api/learningkennis` aan (`urenmcp/mcp.mjs:916`, `learning/kennis.mjs:374`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Met `id`: het artikel, of 404 als het er niet is; regels met een beeldverwijzing gaan uit de inhoud (`urenmcp/mcp.mjs:917-920`). Zonder zoekterm: de eerste 15 artikelen zonder inhoud (`urenmcp/mcp.mjs:922`). Zoekwoorden: zonder accenten en hoofdletters, zonder stopwoorden, hooguit 12 (`urenmcp/kenniszoek.mjs:54-57`, `urenmcp/kenniszoek.mjs:16-18`). Een zoekwoord past exact (1), als woordvorm (0,8), als synoniem uit een vaste lijst (0,6) of met één tikfout (0,5) (`urenmcp/kenniszoek.mjs:52`, `urenmcp/kenniszoek.mjs:74-83`). Een woordvorm: beide woorden vanaf vier letters, hooguit drie letters verschil en het ene begint met het andere (`urenmcp/kenniszoek.mjs:71`). Een tikfout: beide vanaf vijf letters, dezelfde eerste letter en één letter verschil (`urenmcp/kenniszoek.mjs:79`). Gewicht per veld: titel 4, symptoom 3, component, oplossing en bijlagen 2, inhoud 1; een zoekwoord telt één keer, in zijn beste veld (`urenmcp/kenniszoek.mjs:51`, `urenmcp/kenniszoek.mjs:104-113`). Een artikel telt als minstens de helft van de zoekwoorden past, bij één of twee woorden één (`urenmcp/kenniszoek.mjs:99`, `urenmcp/kenniszoek.mjs:115`). De hele vraag letterlijk in titel of symptoom geeft 3 erbij; de score wordt vermenigvuldigd met 0,5 plus het deel van de woorden dat past (`urenmcp/kenniszoek.mjs:116-117`). Bij gelijke score wint een artikel met de status `Geverifieerd (DZT)`, daarna de titel op alfabet (`urenmcp/kenniszoek.mjs:121-122`). Hooguit 15 treffers; van de inhoud worden de eerste 20.000 tekens doorzocht (`urenmcp/kenniszoek.mjs:95`, `urenmcp/kenniszoek.mjs:87`). Elke treffer krijgt zo nodig `let_op` (ongetest, oud, mager; zie `kennis_onderhoud`) (`urenmcp/kenniszoek.mjs:124`, `urenmcp/kenniszoek.mjs:161-164`). Zonder treffer komt er een `tip` bij (`urenmcp/mcp.mjs:925`). Het zoeken gebruikt geen model en geen database (`urenmcp/kenniszoek.mjs:2-3`).
- **Gegevens:** geen eigen SQL; de artikelen komen uit de route van Learning.
- **Toets:** `urenmcp/toets.mjs:367-373`; `urenmcp/toets-kenniszoek.mjs:19-58` en `urenmcp/toets-kenniszoek.mjs:91` (snelheid).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisZoeken` | `urenmcp/mcp.mjs:914` |
| `zoekKennis`, `index`, `past`, `zoekwoorden` | `urenmcp/kenniszoek.mjs:95`, `urenmcp/kenniszoek.mjs:86`, `urenmcp/kenniszoek.mjs:74`, `urenmcp/kenniszoek.mjs:57` |
| `SYNONIEMEN`, `STOP`, `VELDEN`, `SOORT` | `urenmcp/kenniszoek.mjs:21`, `urenmcp/kenniszoek.mjs:16`, `urenmcp/kenniszoek.mjs:51-52` |
