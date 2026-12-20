# SAM-02 Wie is eigenaar van welk bestand

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de verdeling van de repo over twee agents: Codex voor UX/UI, design system en frontend, Claude Code voor backend, database, rechten, toetsketen en uitrol, met een kolom Gedeeld voor bestanden die alleen na afstemming wijzigen.
- **Stand in v1:** vastgelegd in drie documenten: `AGENTS.md:52-61`, `docs/AI_COLLABORATION.md:7-21` en `CLAUDE.md:117-131`. In de code is er geen controle per bestand op wie het wijzigt. `[alleen documentatie]`.
- **Wie:** beide agents; de eigenaar van het portaal beslist bij een keuze die beide raakt (`docs/AI_COLLABORATION.md:17-18`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen. De enige plek waar de code een lijst van bestanden voor Codex kent, is `FRONTEND` in `codex/publicatie.mjs:14`: wat Codex zelf mag publiceren.
- **Regels:** Codex: de browserbestanden `*.js` en `*.html` per app, module-css, `manifest.json`, `*.webmanifest`, `iconen/` en de repository `dzt-style` (`AGENTS.md:57`). Gedeeld: `dzt-schil.js`, de servicewerkers, de bronteksttoetsen van de frontend en `huisstijl/` (`AGENTS.md:57`; reden bij `dzt-schil.js` in `docs/AI_COLLABORATION.md:20-21`). Claude: `server.mjs` en alle andere `*.mjs`, `migraties/`, `scripts/`, Python, de server-HTML voor PDF en mail, `CLAUDE.md` en `AGENTS.md` (`AGENTS.md:57`). Claude herontwerpt geen scherm visueel zonder Codex (`AGENTS.md:58`). Sommige mappen hebben een vaste Claude-sessie als eigenaar (`AGENTS.md:60-61`, `docs/AI_COLLABORATION.md:87-89`). De lijst `FRONTEND` is smaller dan het eigendom van Codex: alleen `portaal/` (`js`, `html`, `css`), `app.js`, `index.html`, `dzt-schil.js`, `werk/scherm.js`, `sales/schermen.js` en `docs/overdracht/*.md` (`codex/publicatie.mjs:14`) `[gecontroleerd]`; `dzt-schil.js` staat daarin terwijl het in de documenten gedeeld is.
- **Gegevens:** geen tabellen.
- **Toets:** `codex/toets.mjs:5-8` toetst alleen de lijst `FRONTEND`; geen toets op het eigendom zelf.
- **Zekerheid:** `[alleen documentatie]` voor de verdeling; `[gecontroleerd]` voor de lijst `FRONTEND`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tabel van eigenaarschap | `AGENTS.md:54-58` |
| Wie doet wat | `docs/AI_COLLABORATION.md:9-15` |
| `FRONTEND`, `alleenFrontend` | `codex/publicatie.mjs:14`, `codex/publicatie.mjs:15` |
