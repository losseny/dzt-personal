# IDT-04 Het agent-account

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de koppeling van Claude op afstand komt binnen als een eigen account met de rol `agent`. Het werkt namens de eigenaar met vaste rechten uit de code en kan alleen een vaste lijst routes aanroepen.
- **Stand in v1:** aan in de code; het account begint inactief (`migraties/951-scherm.sql:21`). Of het in productie actief is, is `[onbekend]`.
- **Wie:** het proces dat de kop `x-dzt-agent` met het juiste geheim meestuurt.
- **Schermen:** geen eigen scherm. Aan- en uitzetten gaat met het vinkje Actief in het scherm Accounts (IDT-23).
- **Routes, functie of taak:** geen eigen route; herkenning in `maakWie` (`server.mjs:422-425`), het account in `gebruiker` (`server.mjs:490-496`), het slot op routes `agentMag` (`server.mjs:393`, toegepast in `server.mjs:1542`).
- **Regels:** De kop telt alleen op het lokale adres, zonder Cloudflare-koppen, met een vergelijking in vaste tijd van de SHA-256 van de kop tegen die van het geheim (`server.mjs:423`). Een verkeerd of leeg geheim geeft geen identiteit, ook niet de eigenaar (`server.mjs:424`). Het geheim wordt bij de start gelezen uit de geheimenstore onder de naam `mcp-agent` (`server.mjs:1752`). Het account is alleen bruikbaar als de rij met de rol `agent` actief is en het account van de eigenaar actief is (`server.mjs:492-494`). `ik` krijgt het id en het e-mailadres van de eigenaar, de rol `agent`, `agentId` en de rechten `cc.eigenaar` en `mail.gebruiken` (`server.mjs:377`, `server.mjs:495`). Alleen de routes in `AGENT_ROUTES` bestaan; de rest is 404 (`server.mjs:380-388`, `server.mjs:1542`). De paden in `AGENT_NOOIT` blijven altijd dicht (`server.mjs:392`). Het agent-account komt nooit binnen via Google, Access of lokaal (`server.mjs:505`, `server.mjs:518`). Het tweede slot van de eigenaar geldt niet voor de agent (`eigenaarslot/slot.mjs:111`). De rol staat niet in `rol_permissie` (`migraties/951-scherm.sql:15-16`). Het account houdt zijn rol en adres en kan niet worden verwijderd (`server.mjs:773-774`, `server.mjs:816`); alleen de eigenaar wijzigt het (`server.mjs:405`).
- **Gegevens:** leest `gebruiker`.
- **Toets:** `scherm/toets.mjs` en `eigenaarslot/toets.mjs:199-201` (de koppeling op afstand kent de Sales-tools niet); de blokken zijn niet regel voor regel gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de herkenning en het slot. Welke tool welke route uit `AGENT_ROUTES` gebruikt, hoort bij de module van de MCP en is hier niet nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `AGENT`, `AGENT_KOP`, `AGENT_RECHTEN` | `server.mjs:375-377` |
| `AGENT_ROUTES`, `AGENT_NOOIT`, `agentMag` | `server.mjs:380`, `server.mjs:392`, `server.mjs:393` |
| De agent-tak in `maakWie` en `gebruiker` | `server.mjs:422`, `server.mjs:490` |
| Het account in de migratie | `migraties/951-scherm.sql:19-21` |
