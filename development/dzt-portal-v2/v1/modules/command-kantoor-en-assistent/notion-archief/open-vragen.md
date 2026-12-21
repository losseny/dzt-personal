# Notion-archief: open vragen

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Wordt de ronde nog gedraaid? Zo ja: wanneer en door wie? Er is geen taak in de code (`notion-archief/archiveer.mjs:154`).
2. Is Notion nog in gebruik naast het portaal, of is het archief nu de laatste kopie? De terugmigratie waarschuwt "alleen terugdraaien
   zolang Notion nog open is" (`migraties/terug/1211-notion-archief.sql:1`).
3. Welke onderdelen hebben hun leidende plek nu in het portaal en welke nog in Notion? `CLAUDE.md:2044` verwijst naar het plan
   `plannen/notion-eruit-18nov.md`, dat buiten de repo staat.
4. Moet het archief ooit een scherm of een zoekfunctie krijgen? `CLAUDE.md:2044`: "nog niet gevraagd".
5. Hoe zijn de rijen met `props._bron = 'notion-mcp'` erin gekomen en kunnen ze opnieuw worden gemaakt? Er is geen code voor
   (`CLAUDE.md:2039-2040`).

## Buiten de code (de stand in productie)

6. Hoeveel rijen en hoeveel bytes staan er in productie in `notion_archief` en `notion_archief_bestand` en hoeveel rijen hebben een
   `fout`?
7. Heeft in productie een andere rol dan `dzt_uren_eigenaar` recht op de tabellen?
8. Welke versie van de Notion-API ondersteunt Notion nog (`2025-09-03`, `notion-archief/archiveer.mjs:16`)?

## Niet onderzocht

9. De werking van `blokkenNaarTekst` per bloksoort (`learning/kennis.mjs:45-70`, module `learning`).
10. Wat de imports in andere modules met de rijen doen (`ketens/ketens-db.mjs`, `klanten/crm-db.mjs`, `bedrijf/bedrijf.mjs`,
    `scripts/strategie.mjs`, `migraties/1586-productdatabase.sql`).
11. Het interval en de versleuteling van de back-up (`backup.mjs`, module `uitrol-en-bewaking`).
