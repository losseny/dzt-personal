# Assistent en gesprek: verschillen tussen documentatie en code

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `docs/dzt-os-api-status.md:7` en `docs/dzt-os-api-status.md:252`: de briefing is niet live, niet samengevoegd | De route en de lezers staan op het meetpunt in de code en worden bij de start aangesloten (`assistent/api.mjs:102-111`, `server.mjs:1668-1669`). Of de server op het meetpunt herstart is, is `[onbekend]` |
| `docs/dzt-os-api-status.md:187`: lukt geen enkele bron of is er geen gebruiker, dan de demo-briefing met `mode: "demo"` | Dan een lege briefing met `mode: 'leeg'`, nooit de demo (`assistent/briefing.mjs:202`, `assistent/briefing.mjs:213-215`); de demo alleen als er geen lezers zijn aangesloten (`assistent/api.mjs:110`) |
| `docs/dzt-os-api-status.md:173`: `next_event` volgt het filter `zakelijkVoorChief` (geen privé, niets vanaf 18:00) | De agenda gaat alleen naar de eigenaar en zonder dat filter, ook privé (`assistent/briefing.mjs:4-5`, `assistent/briefing.mjs:26-28`, `server.mjs:1666-1667`) |
| `docs/dzt-os-api-status.md:178`: het signaal komt uit de groep "Linear, stil" | De groep heet sinds 4 november 2026 "Tickets, stil" (`assistent/briefing.mjs:112`) |
| `docs/dzt-os-api-status.md` noemt alleen `GET /briefing` naast sessies en voorstellen | Er is ook `GET /api/assistant/v1/agenda` (`assistent/api.mjs:102-108`, `assistent/briefing.mjs:222-229`) |
| `CLAUDE.md:1713`: `orders_lezen` en `order_po_koppelen` horen bij de gesprekstools van beide koppelingen | Sinds 18 december 2026 alleen lokaal (`mcp-tools.mjs:337-339`, `server.mjs:386-387`) |
| `CLAUDE.md:1710` noemt negen blokken (concept tot gesprek) | `BLOKKEN` kent ook `tips`, `groei`, `leren`, `learning` en `financien` (`scherm/kern.mjs:28-36`) |
| Commentaar `scherm/kern.mjs:16`: nieuwe blokken komen in `BLOKKEN` en in `BLOK_TEKEN` in app.js, nergens anders | Blokken staan ook in `BLOK_NAMEN` (`mcp-tools.mjs:46`), in `schermAdres` en in `SCHERM_NAAM` (`app.js:3927`, `app.js:3938-3948`); zeven blokken staan niet in `BLOK_TEKEN` maar openen een eigen scherm; `learning` ontbreekt in `SCHERM_NAAM` |
| `CLAUDE.md:189-192`: `mcp.mjs` met vier urentools; Claude kan alleen lezen en nieuwe regels schrijven, nooit wijzigen of wissen. Kopcommentaar `mcp.mjs:5-6` zegt hetzelfde | `mcp.mjs` heeft ook offerte-, import-, rapport- en notitietools en registreert de gesprekstools met o.a. `concept_aanpassen`, `todo_status`, `klant_bijwerken` en `contact_opslaan` met `weg` (`mcp.mjs:99-274`, `mcp-tools.mjs:172`, `mcp-tools.mjs:257-274`, `mcp-tools.mjs:309`) |
| Commentaar `mcp-tools.mjs:8`: geen tool voor weggooien of verwijderen | `contact_opslaan` met `weg: true` haalt een contactpersoon weg (`mcp-tools.mjs:269`, `mcp-tools.mjs:271`); `hr_schrijven` met `weg` haalt een HR-item weg, volgens de beschrijving terug te zetten (`mcp-tools.mjs:675`, `mcp-tools.mjs:689`) |
| `CLAUDE.md:1945`: een regel vuurt pas als de eigenaar hem aanzet; `CLAUDE.md:1959`: `GET /api/vraagdztregels` alleen de eigenaar; kop `vraagdzt/toets.mjs:3-4`: een regel aanzetten alleen door de eigenaar | Ook de techlead ziet de schaduw, zet regels aan en terug en leest de regels en meting (`vraagdzt/vraag.mjs:61`, `vraagdzt/vraag.mjs:163`, `vraagdzt/vraag.mjs:179`); `CLAUDE.md:3897-3898` en `vraagdzt/toets.mjs:97` beschrijven dat wel |
| `CLAUDE.md:1959`: `GET /api/vraagdztregels` als manier om te meten | Geen scherm in de `.js`-bestanden roept deze route aan; alleen de toets (`vraagdzt/toets.mjs:105-107`, `vraagdzt/toets.mjs:146-148`) |
| Commentaar `vraagdzt/vraag.mjs:4-6`: een Snelantwoord of Beslisboom vuurt als de eigenaar hem aanzette | Ook als de techlead hem aanzette (`vraagdzt/vraag.mjs:58-61`) |

Niet als verschil gevonden in de gelezen secties: het scherm-kanaal (`CLAUDE.md:1709`), `GET /api/project` en de gespreksnotities (`CLAUDE.md:1711`), het agent-account (`CLAUDE.md:1714`), de lagen van Vraag DZT, Wat we al weten en de zaairegels (`CLAUDE.md:1942-1966`).
