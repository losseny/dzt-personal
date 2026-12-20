# Samenwerking: regels en grenzen

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de code van deze module altijd afdwingt of nooit doet, los van één functionaliteit.

## De publicatieroute voor Codex

1. **Vier stappen op dezelfde commit.** Aanvraag, review, goedkeuring en publicatie hangen aan één `sha`; verandert de branch, dan weigert de review of de publicatie (`scripts/codex.mjs:57`, `scripts/codex.mjs:66`, `codex/publicatie.mjs:41-42`).
2. **Alleen bestanden uit `FRONTEND`.** `portaal/` (`js`, `html`, `css`), `app.js`, `index.html`, `dzt-schil.js`, `werk/scherm.js`, `sales/schermen.js` en `docs/overdracht/*.md`; nooit een leeg of gemengd lijstje en hooguit 40 paden (`codex/publicatie.mjs:14-15`). Het wordt bij de aanvraag en opnieuw bij het publiceren getoetst (`scripts/codex.mjs:48`, `scripts/codex.mjs:69`).
3. **Goedkeuren alleen met de eigen klik via Access.** De route eist `ik.access`; de server zet dat alleen bij een geldige Access-identiteit van dezelfde persoon die niet lokaal is (`codex/publicatie.mjs:38`, `server.mjs:1595`).
4. **Alleen de eigenaar bestaat voor deze route.** Ieder ander en het agent-account krijgen 404 (`codex/publicatie.mjs:26`).
5. **Publiceren alleen met de vlag aan, binnen een venster en na de volle keten** (`scripts/codex.mjs:63`, `scripts/codex.mjs:65`, `scripts/codex.mjs:72-74`).
6. **Geen herstart.** Het script voegt samen en controleert twee adressen; het start of stopt de server niet (`scripts/codex.mjs:9`, `scripts/codex.mjs:76-82`).
7. **Wie de omgeving `DZT_AGENT=codex` heeft, reviewt niet en zet de vlag niet** (`scripts/codex.mjs:54`, `scripts/codex.mjs:94`).
8. **In de tabel alleen id's, hashes, paden, standen, de titel en een korte reden** (`migraties/1506-codex-publicatie.sql:6-18`).

## Release notes

1. **Schrijven kan alleen met de eigenaarsrol van de database**; het portaal leest alleen (`migraties/1199-releases.sql:34-35`, `releases/release.mjs:12`).
2. **Geen klantnaam in een note voor het team** (`releases/releases.mjs:54-56`).
3. **Een versie is uniek** en wordt bij het schrijven vastgelegd (`migraties/1199-releases.sql:11`, `releases/releases.mjs:60-61`).
4. **Notes alleen voor de eigen kring; notes voor de eigenaar alleen voor de eigenaar; het agent-account nooit** (`releases/releases.mjs:15`, `releases/releases.mjs:21`, `releases/releases.mjs:27`).
5. **Gezien gaat nooit terug** (`releases/releases.mjs:39`).

## Audit

| Audit-actie | Waar | Vindplaats |
|---|---|---|
| `codex.goedgekeurd` | bij Ja op een aanvraag | `codex/publicatie.mjs:44` |
| `codex.afgewezen` | bij Nee op een aanvraag | `codex/publicatie.mjs:44` |

Geen audit bij: de aanvraag, de review, het publiceren, het terugdraaien en het zetten van de vlag (alleen een logregel in de uitvoer, `scripts/codex.mjs:18`, `scripts/codex.mjs:50`, `scripts/codex.mjs:60`, `scripts/codex.mjs:84`, `scripts/codex.mjs:92`, `scripts/codex.mjs:97`); het schrijven van een release note (`releases/releases.mjs:50-65`); Gezien (`releases/releases.mjs:31-41`).

## Idempotentie

- `POST /api/releases` vraagt geen `Idempotency-Key` (`server.mjs:1116`, `server.mjs:1137`); herhalen verandert niets door `greatest` (`releases/releases.mjs:39`).
- `POST /api/codexpublicatie` staat niet in `ZONDER_BON` (`server.mjs:1116`); een tweede besluit op dezelfde aanvraag geeft 409 omdat de stand niet meer `gereviewd` is (`codex/publicatie.mjs:42-43`).
- Een tweede aanvraag voor dezelfde commit botst op de unieke `sha` (`migraties/1506-codex-publicatie.sql:9`).

## Privacy

- Een release note voor het team gaat naar de hele eigen kring, ook naar de rol stagiair (`server.mjs:328`, `releases/releases.mjs:47`).
- `releases/toets.mjs:16-18` bevat namen en e-mailadressen als toetsgegevens: namen niet overgenomen.
- Het adres van de eigenaar staat hard in `server.mjs:316` en `kantoor/feedback-claude.mjs:88`: niet overgenomen.
