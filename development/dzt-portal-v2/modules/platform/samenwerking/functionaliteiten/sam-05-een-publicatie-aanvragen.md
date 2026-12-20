# SAM-05 Een publicatie aanvragen (Codex)

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Codex biedt één commit op een eigen branch aan om te publiceren. Het script legt de aanvraag vast met branch, commit, basis, bestanden en titel.
- **Stand in v1:** gebouwd; de aanvraag zelf vraagt de vlag `codex.publicatie` niet (`scripts/codex.mjs:36-51`). Publiceren kan pas met de vlag aan en die begint uit (`migraties/1506-codex-publicatie.sql:19-21`). `[gecontroleerd]`.
- **Wie:** wie het script draait op de server; het script opent de database met de eigenaarsrol (`scripts/codex.mjs:20`). Er is bij deze opdracht geen controle op `DZT_AGENT`.
- **Schermen:** geen scherm; de opdrachtregel `npm run codex -- aanvraag <worktree> "<titel>"` (`package.json:103`, `scripts/codex.mjs:4`).
- **Routes, functie of taak:** `scripts/codex.mjs:36-51` (het script hoort bij de module uitrol-en-bewaking); de regel voor bestanden is `alleenFrontend` in `codex/publicatie.mjs:14-15`.
- **Regels:** een titel van één regel tot 120 tekens (`scripts/codex.mjs:38`). De branch heet `codex/<onderwerp>` (`scripts/codex.mjs:40`; dezelfde vorm als de controle in `migraties/1506-codex-publicatie.sql:8`). De worktree heeft geen ongecommitte wijzigingen (`scripts/codex.mjs:41`). De commit staat bovenop de huidige `module-1-uren` (`scripts/codex.mjs:42-43`). Alleen bestanden toevoegen of wijzigen: een verwijdering, een hernoeming of een symlink weigert hij (`scripts/codex.mjs:45-46`). Alle paden moeten in `FRONTEND` vallen, minstens één en hooguit 40 (`scripts/codex.mjs:48`, `codex/publicatie.mjs:14-15`; ook `migraties/1506-codex-publicatie.sql:11`). Eén rij per commit: `sha` is uniek (`migraties/1506-codex-publicatie.sql:9`). De nieuwe rij krijgt de stand `aangevraagd` (`migraties/1506-codex-publicatie.sql:13`). Het script schrijft een logregel naar de uitvoer, geen audit (`scripts/codex.mjs:50`).
- **Gegevens:** schrijft `codex_publicatie`.
- **Toets:** `codex/toets.mjs:5-8` (alleen `alleenFrontend`); voor het script zelf geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Of er op het meetpunt aanvragen in productie staan, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `aanvraag` | `scripts/codex.mjs:36` |
| `FRONTEND`, `alleenFrontend` | `codex/publicatie.mjs:14`, `codex/publicatie.mjs:15` |
| De tabel | `migraties/1506-codex-publicatie.sql:6-18` |
