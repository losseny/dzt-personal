# Uren-MCP: open vragen en niet onderzocht

**Module:** [Uren-MCP](uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (de eigenaar, het team):

- Welke van de elf flags staan in productie aan? De documentatie noemt alleen `mcp.kennis` (`CLAUDE.md:2685-2686`).
- Is `config.urenmcp_aud` in productie gezet en werken beide adressen nog, of is het oude adres al uit?
- Wie gebruikt de koppeling en welke tools worden echt aangeroepen? De auditregels `mcp.%` en `urenmcp.%` in `audit_event` kunnen dat laten zien; dat is niet onderzocht.
- Geeft `dashboard_lezen` in productie een antwoord of `serverfout` (zie [knelpunten](knelpunten.md) punt 1)?
- Heeft iemand een eigen rij in `mcp_limiet`?
- Is het de bedoeling dat de uitleg voor het team (`docs/uren-mcp.md`) facturen, documentatie per project en `ticket_naar_sales` niet noemt?
- Welke rollen hebben in productie `werk.gebruiken`, `werk.eigen`, `offerte.schrijven`, `product.lezen`, `notitie.schrijven`, `beheer.stamdata` en `beheer.accounts`?

Wat buiten de code ligt:

- De inrichting in Cloudflare (Access-app, DNS, tunnel) voor de twee adressen; `CLAUDE.md:2655-2656` zegt dat de eigenaar die zelf inricht `[alleen documentatie]`.
- De instellingen van de connector in Claude bij elke collega.
- Het plan `plannen/mcp-uitbreiding-verslag-17nov.md` waar `migraties/1190-mcp-limieten.sql:1` en `CLAUDE.md:3077` naar verwijzen; het staat niet in de repo.

Wat niet is onderzocht:

- De routes die de tools aanroepen: wat zij keuren, schrijven en teruggeven. Elke regel in een functionaliteit die "hoort bij de route" zegt, is alleen uit de beschrijving van de tool of een commentaar bekend.
- Wat er wegvalt doordat een tool een routefunctie rechtstreeks aanroept (`server.mjs:1276`) in plaats van via HTTP: de laag van `server.mjs` rond een route (sloten per host en rol, de mutatielaag) loopt daar niet langs. Welke keuringen dat zijn, is `[onbekend]`.
- De werking van `eigenaarSlot.poort` voor dit adres (`server.mjs:1300-1301`).
- De inhoud van de blokken in `urenmcp/toets.mjs` voorbij de kopregels en de regels die in het hoofdbestand staan.
- De teruggaande migraties `migraties/terug/1190-mcp-limieten.sql` en `migraties/terug/1340-mcp-stijl.sql`.
- Of het zoeken op tekst alle routes vond: de telling van 70 aangeroepen routes komt uit het patroon `'METHODE /api/...'` in `urenmcp/mcp.mjs`.

Voor de inventaris: `inventaris/routes/urenmcp.md` noemt bij `urenmcp/mcp.mjs` twee routes (regel 581 en 664) die aanroepen zijn van routes van de module Projecten en geen eigen routes van deze module.
