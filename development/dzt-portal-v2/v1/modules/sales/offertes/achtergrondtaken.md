# Offertes: achtergrondtaken

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `offerte-uit-mail` | AI (`achtergrond.mjs:39`) | `2 * 60e3` | Hooguit één geplande mailactie `offerteconcept` omzetten in een concept-offerte, als het beleid op `aan` staat (OFF-10). Model: `vraagClaudeCli` met `sonnet` en een klok van twee minuten | `server.mjs:1948-1954`, `offerte-uit-mail.mjs:87` |
| `offertemail` | regel (`achtergrond.mjs:45`) | `300_000` | Klaarstaande Gmail-concepten van offertes nalopen en bij precies deze PDF in Verzonden de offerte op verstuurd zetten (OFF-21). Draait alleen als `UREN_PG` niet gezet is | `server.mjs:2262`, `server.mjs:2353-2357`, `sales.mjs:358` |

Geen taak meer: de catalogus uit Notion (`syncNotionProducten`) las volgens het commentaar tot 18 november 2026 elke zes uur; er is geen
aanroep meer in de code (`server.mjs:1946`, zie OFF-36).

Elders gestart en van belang voor deze module (niet van deze module): de taak die mailacties maakt, waaronder `offerteconcept`
(`mail/acties.mjs`, genoemd in `offerte-uit-mail.mjs:6`); ook het Kantoor dat via `maakOfferte` een concept opstelt uit een
leveranciersofferte (`server.mjs:1807-1816`).
