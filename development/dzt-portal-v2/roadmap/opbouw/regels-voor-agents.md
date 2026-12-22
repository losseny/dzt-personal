# Opbouw: de regels voor agents en het bijhouden van de documentatie

> **Status:** gebouwd; staat in `main` van `~/Projects/dzt-portal-v2` (commit `3f1656b`), samengevoegd op 22 december 2026 na akkoord van Losseny: *"oke merge maar"*
> **Bijgewerkt tot:** 22 december 2026

**Hoort bij:** [opbouw.md](opbouw.md) en [documentatie-in-de-repo.md](documentatie-in-de-repo.md).

**Waarom dit bestand bestaat:** Losseny, 22 december 2026: *"docs moet nu echt goed worden bijgehouden en dat moet echt van nu. ik denk dat het
nu tijd is voor claude.md, maar eerst een agents.md"*. Als inspiratie gaf hij zijn eigen voorbeeld, `agents-example.md`.

## Wat er staat

| Bestand | Wat |
|---|---|
| `AGENTS.md` | de regels: wat nooit mag, hoe je werkt, waar je wat vindt en wanneer iets klaar is |
| `CLAUDE.md` | verwijst alleen naar `AGENTS.md`, zodat de regels op één plek staan |
| `npm run docs:check` | vergelijkt elk document met zijn code en meldt welke achterlopen |

## De skill voor het documenteren

Losseny, 22 december 2026: *"ik wil een skill voor het docuemtern precies hoe we hier hebben gedaan"*, met `doc-skill.md` als voorbeeld. De
skill `documentation` staat in `.claude/skills/documentation/` van het portaal (commit `ae81743`), samengevoegd op 22 december 2026 na akkoord
van Losseny: *"merge maar"*.

- `SKILL.md`: de stappen na een codewijziging, een nieuw document, mappen, schrijven en besluiten.
- `groups.md`: een groep beschrijven voordat hij wordt gebouwd en wat er daarna verandert.
- Keuze van Claude, gemeld voor het samenvoegen: een gebouwde module krijgt een eigen map binnen zijn groep, zoals
  `04-modules/klanten/contactpersonen/`.

## Hoe het is ingevuld (Claude)

- De regels zijn in het Engels, net als de code. De documentatie blijft Nederlands.
- Uit het voorbeeld overgenomen: harde grenzen bovenaan, documentatie in dezelfde wijziging en een vaste controle voor "klaar".
- Niet overgenomen, omdat het voor het portaal niet is afgesproken: kaarten in Deck, voortgangsrapporten en releasebranches.
- Een branch wordt samengevoegd zonder squash of rebase, want de documenten verwijzen naar commits.

## Open

- De controle draait alleen als iemand hem start. Een pipeline of een git-hook is er nog niet.
- De skill is nog niet in een nieuwe sessie uitgeprobeerd.
