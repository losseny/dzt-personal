# Rinkel: herkomst

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort (besluit, gezegd, gevraagd, waarneming, regel) | Wat | Bron |
|---|---|---|---|---|
| 3 november 2026 | Dennie | gezegd | "RINKEL" bij punt P11 van een plan over portaal en modules van 30 oktober 2026 | `rinkel/routes.mjs:2`; `migraties/1082-rinkel.sql:1`; het plan `plannen/portaal-en-modules-30okt.md` staat niet in de repo |
| 3 november 2026 | Dennie | besluit | "bouw maar alvast" | `migraties/1082-rinkel.sql:1` |
| 3 november 2026 | `[onbekend]` | regel | Een regel, geen AI; het nummer van de beller wordt nooit bewaard, ook niet van een onbekende beller | `migraties/1082-rinkel.sql:1-3`; `rinkel/routes.mjs:6` |
| 3 november 2026 | `[onbekend]` | waarneming | Rinkel tekent zijn verzoeken niet; daarom een sleutel in het adres en de afzenderadressen als tweede slot | `rinkel/routes.mjs:6-7` |
| 3 november 2026 | `[onbekend]` | waarneming | De twee afzenderadressen komen uit de documentatie van Rinkel (developers.rinkel.com, tutorial Webhooks) | `rinkel/routes.mjs:13` |
| 3 november 2026 | `[onbekend]` | waarneming | Rinkel wil binnen 2 seconden een 200: eerst antwoorden, dan verwerken | `server.mjs:1445-1446` |
| 3 november 2026 | `[onbekend]` | regel | Een gesprek alleen met een herkende klant en hooguit een dag bewaren | `migraties/1082-rinkel.sql:10` |
| 18 november 2026 | Dennie | gezegd | "Notion eigenlijk zo snel mogelijk stoppen ... Het moet allemaal via de portal en dan met de MCP"; daarna werkt Wie belt er met `crm.postgres` uit PostgreSQL "ongewijzigd" | `CLAUDE.md` (Klanten, contacten, projecten en contracten in PostgreSQL), `CLAUDE.md:1987`, `CLAUDE.md:1991-1993` |

Wie de keuzes voor het opruimen bij het volgende gesprek, het domein voor het team en het weigeren zonder `cf-connecting-ip` heeft gemaakt, staat
niet in de bron `[onbekend]`.
