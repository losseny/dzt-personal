# Samenwerking: open vragen en niet onderzocht

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Alleen een mens kan dit beantwoorden

1. Staat de vlag `codex.publicatie` in productie aan of uit? Zijn de twee open punten uit `AGENTS.md:120-122` opgelost?
2. Is er ooit een publicatie langs de route van Codex gedaan? De tabel `codex_publicatie` in productie is niet gelezen.
3. Wordt er na elke uitrol die een gebruiker merkt een release note geschreven (`CLAUDE.md:90-98`)? Wie doet dat in de praktijk?
4. Welke documenten in `docs/` gelden nog en welke zijn alleen geschiedenis? Zie de lijst in [documentatie/docs-overzicht.md](documentatie/docs-overzicht.md).
5. Welke secties van `CLAUDE.md` gelden nog? Het bestand zegt het per sectie soms zelf (vervangen, verwijderd), niet overal.
6. Het bestand met de harde grenzen van het bedrijf waar `AGENTS.md:6-7` en `CLAUDE.md:32` naar verwijzen, staat buiten de repo. Wat staat erin en wijkt het af?
7. Zijn de nakijkpunten van het handboek uitgezocht (`docs/handboek/README.md:202`, `docs/handboek/uitrollen.md:193`)?
8. Werkt Codex op het meetpunt nog mee aan de repo? Volgens welke van de documenten?

## Buiten de code

- De plannen in de map `plannen` op de pc van de eigenaar (onder meer het plan van de publicatieroute, `codex/publicatie.mjs:2`; het analyseverslag van de samenwerking, `CLAUDE.md:121`).
- De repository `dzt-style` (`AGENTS.md:74-81`).
- De geplande taak van de feedbackronde (`kantoor/feedback-claude.mjs:2-3`).

## Niet onderzocht

- De inhoud van `CLAUDE.md` voorbij regel 193: alleen de koppen en de eerste regel van elke sectie. De indeling per module in [documentatie/claude-md-secties.md](documentatie/claude-md-secties.md) is daarop gemaakt.
- De inhoud van de bestanden in `docs/`, behalve `docs/AI_COLLABORATION.md` en `docs/overdracht/README.md` (helemaal) en de koppen van `docs/ARCHITECTURE.md`, `docs/CODEX_ONBOARDING.md`, `docs/FRONTEND_BACKEND_CONTRACT.md`, `docs/DESIGN_SYSTEM.md`, `docs/handboek/README.md` en `docs/handboek/uitrollen.md`.
- Of de paragrafen van het contract (`docs/FRONTEND_BACKEND_CONTRACT.md`) kloppen met de routes, behalve die van `codexpublicatie`.
- `productieslot.mjs` en `productieslot-toets.mjs` (module uitrol-en-bewaking).
- `portaal/toets.mjs` en `urenmcp/toets.mjs` op wat ze van het blok van Codex en van `wat_is_nieuw` dekken.
- De stijl van het venster Wat is er nieuw (de klassen `wat-nieuw` en `wn-rel`).
- Hoe `ik.command` wordt gezet (`portaal/portaal.js:2789`); dat hoort bij de modules home en command.
