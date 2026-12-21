# BDR-04 De import uit het Notion-archief draaien

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdracht op de server leest vaste pagina's uit het Notion-archief in de database, zet ze om naar regels en vervangt daarmee de vorige inhoud van `bedrijf_gegeven`. Niets gaat terug naar Notion.
- **Stand in v1:** aan; alleen met de hand, geen achtergrondtaak en geen npm-script (`bedrijf/bedrijf.mjs:5`, `bedrijf/bedrijf.mjs:101-105`; `package.json` heeft alleen `toets:bedrijf`, `package.json:62`).
- **Wie:** wie op de server `node bedrijf/bedrijf.mjs importeer` draait met de databaserol `eigenaar` (`bedrijf/bedrijf.mjs:102-103`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importeer(eig)` (`bedrijf/bedrijf.mjs:58`), gestart door het blok onderaan (`bedrijf/bedrijf.mjs:101-105`). Het omzetten zelf is `uitArchief`: [BDR-05](bdr-05-registratie-vorig-adres-en-contactpersoon-uit-het-profiel.md) tot en met [BDR-08](bdr-08-website-trainingspartner-en-reiskostenregeling.md).
- **Regels:**
  - Leest vier pagina's op id en alle pagina's (`soort = 'page'`) onder de Vendors-database (`bedrijf/bedrijf.mjs:60-62`). De id's staan vast in `BRON` (`bedrijf/bedrijf.mjs:11-17`).
  - Geeft terug hoeveel rijen er zijn geschreven en welke bronnen ontbraken (`ontbreekt`): een bron zonder pagina of een lege Vendors-lijst (`bedrijf/bedrijf.mjs:64`, `bedrijf/bedrijf.mjs:75`).
  - Levert het uitlezen geen enkele rij op, dan blijft de vorige import staan en komt `overgeslagen: true` terug (`bedrijf/bedrijf.mjs:65-66`).
  - Anders in één transactie: alles uit `bedrijf_gegeven` wissen en de nieuwe rijen invoegen; bij een fout `ROLLBACK` en de fout gaat door (`bedrijf/bedrijf.mjs:67-74`).
  - Ontbreekt een deel van de bronnen maar levert de rest wel rijen op, dan wordt toch alles vervangen; de rijen van de ontbrekende bron zijn daarna weg (`bedrijf/bedrijf.mjs:64-71`) `[gecontroleerd]` uit de code, niet in een toets gezien.
  - Op de opdrachtregel schrijft het een regel JSON met `event: 'bedrijf_import'` en de uitkomst (`bedrijf/bedrijf.mjs:104`).
  - De opdrachtregel werkt alleen als `import.meta.url` gelijk is aan `file:///` plus het pad van het script met `/` (`bedrijf/bedrijf.mjs:101`); zie [knelpunten](../knelpunten.md) punt 1.
  - Geen audit (`bedrijf/bedrijf.mjs:58-76`).
- **Gegevens:** leest `notion_archief`; wist en schrijft `bedrijf_gegeven`.
- **Toets:** `bedrijf/toets.mjs:58-70`: `ontbreekt` bij twee missende pagina's, opnieuw draaien verdubbelt niet, alle pagina's weg geeft `overgeslagen` en wist niets. Het blok van de opdrachtregel heeft geen toets.
- **Zekerheid:** `[gecontroleerd]`. Wanneer en hoe vaak de import in productie is gedraaid, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importeer` | `bedrijf/bedrijf.mjs:58-76` |
| `BRON` | `bedrijf/bedrijf.mjs:11-17` |
| de opdrachtregel | `bedrijf/bedrijf.mjs:101-105` |
| de transactie | `bedrijf/bedrijf.mjs:67-74` |
