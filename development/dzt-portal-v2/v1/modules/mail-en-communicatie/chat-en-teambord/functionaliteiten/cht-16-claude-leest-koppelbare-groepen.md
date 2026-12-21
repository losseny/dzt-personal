# CHT-16 Claude leest koppelbare groepen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar laat Claude op zijn eigen pc de koppelbare groepen waar hij lid van is opsommen en de berichten van één groep lezen, door het privacyfilter, zonder iets te wijzigen.
- **Stand in v1:** achter de flag `chat.koppeling` (`chat/routes.mjs:15`, getoetst op `chat/routes.mjs:78`, anders 404); de flag staat uit (`migraties/1436-chat-koppelbaar.sql:11`).
- **Wie:** alleen de eigenaar: niet de agent, `ik.lokaal`, recht `cc.eigenaar` en e-mail gelijk aan de eigenaar (`alleenEigenaar`, `chat/routes.mjs:76-79`; `isFitEigenaar`, `fit/routes.mjs:17`). Iedereen anders krijgt 404. `chatkoppeling` staat in `AGENT_NOOIT` (`server.mjs:392`).
- **Schermen:** geen scherm; de MCP-tools `chat_groepen` en `chat_lezen` (`mcp-tools.mjs:618-640`), alleen in de lokale stdio-MCP (`mcp.mjs:274`, `chat: true`; `mcp-tools.mjs:56`, `mcp-tools.mjs:75`). In `mcp-http.mjs` komt "chat" niet voor.
- **Routes, functie of taak:** `GET /api/chatkoppeling` (`chat/routes.mjs:231-239`), `GET /api/chatkoppeling/:id?na=&limiet=` (`chat/routes.mjs:242-255`).
- **Regels:**
  - Koppelbaar = naam, `koppelbaar_sinds` gevuld en minstens drie leden (`KOPPELBAAR`, `chat/routes.mjs:101`); de eigenaar moet lid zijn (`chat/routes.mjs:236`, `chat/routes.mjs:245`).
  - De lijst: hooguit 50 groepen met naam, sinds, wie markeerde, de namen van de leden en het aantal berichten van het afgelopen jaar (`chat/routes.mjs:233-237`).
  - Lezen: `limiet` standaard 100, tussen 1 en `MAX_LEZEN` (200); de nieuwste daarvan, oplopend; met `na` alleen wat daarna komt; alleen berichten van het afgelopen jaar, ook van voor het markeren (`chat/routes.mjs:16`, `chat/routes.mjs:247-250`).
  - De berichten gaan door `filterStap`; faalt het filter, dan 503 en wordt er niets teruggegeven (`chat/routes.mjs:252`). Het antwoord noemt de stand van het filter (`filterStand`) en `meer` (`chat/routes.mjs:254`).
  - Geen wijziging van `gelezen_tot` of de inbox (`chat/routes.mjs:241`, geen `UPDATE` in `chat/routes.mjs:242-255`).
  - Audit `chat.koppeling.lezen` met alleen het aantal (`chat/routes.mjs:253`).
  - Er is geen schrijfroute en geen schrijftool (`chat/routes.mjs:14`, `mcp-tools.mjs:615`).
  - De omschrijving van de tools zegt dat Claude alleen op vraag van de eigenaar leest en de inhoud nergens vastlegt (`mcp-tools.mjs:620-621`, `mcp-tools.mjs:628-631`); dat kan de server niet nagaan `[alleen documentatie]` (`CLAUDE.md:3696`).
- **Gegevens:** leest `chat_gesprek`, `chat_lid`, `chat_bericht`, `gebruiker`; schrijft `audit_event`.
- **Toets:** `chat/toets.mjs:148-267`; `scherm/toets.mjs:320` (de agent krijgt de routes niet).
- **Zekerheid:** `[gecontroleerd]`; wat `filterStap` precies vervangt, is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `alleenEigenaar`, `KOPPELBAAR` | `chat/routes.mjs:76`, `chat/routes.mjs:101` |
| `'GET /api/chatkoppeling/:id'` | `chat/routes.mjs:242` |
| `registreerChat` | `mcp-tools.mjs:617` |
