# Privé: verschillen tussen documentatie en code

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:639-640` (Verbouwing): schakelaar uit = 404 en geen menu-item | Het menu-item Verbouwing in Alles heeft geen voorwaarde en staat er altijd (`app.js:567`); het scherm meldt dan "Verbouwing staat uit." (`app.js:9313`). De vlag `verbouwing` in `/api/ik` bestaat wel (`server.mjs:658`) |
| `CLAUDE.md:663` (Groei): niets gaat naar een model, het team, een push of een log; commentaar `groei/routes.mjs:11-12`: de coach kiest zijn zin met code, niet met een model | Sinds 28 oktober 2026 stuurt het leiderschapsrapport het kompas, de doelen en gewoontes, de reflectie-antwoorden en de eigen vragen naar een model en stuurt het een push (`groei/rapport.mjs:80-93`, `groei/rapport.mjs:193-196`, `groei/rapport.mjs:231`). De coach zelf gebruikt geen model |
| `migraties/1010-groei-rapport.sql:23`: het rapport "Alleen samen met cc.groei" | De taak kijkt alleen naar `groei.rapport` (`groei/rapport.mjs:222`); met `cc.groei` uit maakt hij toch rapporten. Lezen kan dan niet: de leesroute vraagt `cc.groei` (`server.mjs:991`) |
| `groei/rapport.mjs:7` verwijst naar een sectie "Leiderschapsrapport" in `CLAUDE.md` | In de `CLAUDE.md` van de repo staat geen sectie met die naam (zoeken op "Leiderschapsrapport" geeft niets). Welke `CLAUDE.md` bedoeld is, is `[onbekend]` |
| `CLAUDE.md:658` (Groei): tien eigen tekeningen in `groei/beelden` | `BEELDEN` heeft veertien namen (`groei/start.mjs:11`) en de map heeft veertien bestanden |
| `groei/leren.mjs:2` en `migraties/607-groei-leren.sql:1` verwijzen naar `plannen/leren-groei-25okt.md` | Die map staat niet in de repo; niet te controleren `[alleen documentatie]` |
| `CLAUDE.md` heeft geen sectie over Dagelijks leren of het leiderschapsrapport | De code heeft beide (`groei/leren.mjs`, `groei/rapport.mjs`); de afspraken staan alleen in de commentaren en migraties |

Niet als verschil gevonden in de gelezen secties: Fit (`CLAUDE.md:615-633`), Financiën (`CLAUDE.md:666-685`) en Strategie
(`CLAUDE.md:3430-3448`) komen op de gelezen punten (wie, schakelaar, back-up, tabellen, MCP, audit) overeen met de code. De getallen
over de inhoud (fasen, stappen, coachzinnen, het doel van Financiën) zijn niet nagelopen omdat ze privé-inhoud zijn.
