# SAM-01 De werkregels voor agents (`AGENTS.md`)

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één bestand in de hoofdmap dat zegt wat een agent in deze repo nooit doet, altijd doet en wie waarvan eigenaar is. Het noemt zichzelf bindend voor elke agent (OpenAI Codex, Claude Code en andere) en verwijst voor de uitleg naar `docs/` (`AGENTS.md:3`). Het heeft negen paragrafen: Nooit (`AGENTS.md:15`), Altijd (`AGENTS.md:32`), Wie is eigenaar van wat (`AGENTS.md:52`), Stijl (`AGENTS.md:63`), Het design system wijzigen (`AGENTS.md:74`), Iets nodig van de backend (`AGENTS.md:83`), Taal en tekst (`AGENTS.md:89`), Klaar betekent (`AGENTS.md:94`) en Publiceren door Codex (`AGENTS.md:101`).
- **Stand in v1:** het document bestaat (125 regels). Geen code leest het: zoeken op `AGENTS.md` in `.mjs`, `.js` en `.json` geeft alleen `codex/toets.mjs:6`, waar het pad als niet te publiceren wordt getoetst. `[gecontroleerd]`.
- **Wie:** elke agent die in de repo werkt; er hoort geen rol of recht in het portaal bij.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route en geen taak; een document. Wat de code van deze regels zelf afdwingt: het productieslot (`productieslot.mjs:7`, module uitrol-en-bewaking), de lijst `FRONTEND` (`codex/publicatie.mjs:14`) en de publicatieroute (SAM-05 tot en met SAM-11).
- **Regels:** uit het document, `[alleen documentatie]` tenzij er een vindplaats in de code bij staat. Nooit: werken of iets starten in de productiemap (`AGENTS.md:17-18`); de start- en uitrolcommando's draaien (`AGENTS.md:19-22`; het slot staat in `productieslot.mjs:7`); de productiedatabase, `config.json` en de geheimenstore aanraken (`AGENTS.md:23`); migraties, SQL, `db.mjs`, rechten, verzend- en verwijdercode en integraties wijzigen (`AGENTS.md:24`); `server.mjs` wijzigen (`AGENTS.md:25`); `dzt-app.css` in deze repo bewerken (`AGENTS.md:26`); uitrollen of herstarten, met de publicatieroute als enige uitzondering voor Codex (`AGENTS.md:27-28`); samenvoegen met een rode toets (`AGENTS.md:29`); klantnamen, echte adressen of echte bedragen in voorbeelden, toetsen, screenshots of documenten (`AGENTS.md:30`). Altijd: een eigen worktree per onderwerp (`AGENTS.md:34-42`), de proefserver (`AGENTS.md:43-44`), de modultoets na elke wijziging en de volle keten vlak voor samenvoegen (`AGENTS.md:45-46`), kleine stappen per scherm (`AGENTS.md:47-48`), één onderwerp per branch met een vaste slotregel per agent in de commit (`AGENTS.md:49-50`). Bij strijd gaan de harde grenzen van het bedrijf voor, uit een bestand buiten de repo (`AGENTS.md:6-11`).
- **Gegevens:** geen tabellen.
- **Toets:** `codex/toets.mjs:6` (het pad `AGENTS.md` mag nooit via de publicatieroute); verder geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` dat het document dit zegt. Of agents zich eraan houden en of het bestand buiten de repo met de harde grenzen hetzelfde zegt, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De negen paragrafen | `AGENTS.md:15`, `AGENTS.md:32`, `AGENTS.md:52`, `AGENTS.md:63`, `AGENTS.md:74`, `AGENTS.md:83`, `AGENTS.md:89`, `AGENTS.md:94`, `AGENTS.md:101` |
| Het slot waar paragraaf 1 naar verwijst | `productieslot.mjs:7` |
| De toets op het pad | `codex/toets.mjs:6` |
