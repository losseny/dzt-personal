# Assistent en gesprek: flags en instellingen

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Schakelaars in de database

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `instelling` `vraagdzt` (`{ stand }`: `uit`, `eigenaar`, `team`) | Wie Vraag DZT ziet; zonder rij `uit` | `eigenaar` | `migraties/1344-vraagdzt.sql:34`, `vraagdzt/vraag.mjs:21`, `vraagdzt/vraag.mjs:54-56` |
| `instelling` `vraag_team` (`{ stand }`: `uit`, `schaduw`, `aan`) | De oudere Vraag DZT van oktober (`kantoor/vraag.mjs`, ASS-50; sinds 21 december 2026 bij deze module); door 1344 op `uit` gezet; zonder rij `uit`; bij `uit` geven `GET` en `POST /api/vraag` 404 (`kantoor/vraag.mjs:109-110`). Te zetten en te lezen met `npm run vraag -- stand\|uit\|schaduw\|aan` (ASS-49) | `schaduw` (1016), `uit` na 1344 | `migraties/1016-vraag.sql:21`, `migraties/1344-vraagdzt.sql:35`, `scripts/vraag.mjs:9`, `scripts/vraag.mjs:14`, `package.json:91` |
| vlag `learning` en vlag `learning.kennis` | Of de kennisbank meedoet in Vraag DZT (`r.kennis`) | `learning.kennis`: true volgens [inventaris/vlaggen.md](../../../inventaris/vlaggen.md) | `zoek/zoek.mjs:171`, `zoek/zoek.mjs:179`, `vraagdzt/vraag.mjs:122`, `vraagdzt/vraag.mjs:247` |
| vlag van Werk (`WERK_VLAG`) | Of tickets meedoen in de sleutelkaarten (`r.werk`) | zie de module Service | `zoek/zoek.mjs:171`, `zoek/zoek.mjs:177`, `vraagdzt/vraag.mjs:76` |
| `gebruiker.actief` van het agent-account | De koppeling op afstand aan of uit (de noodknop) | `false` | `migraties/951-scherm.sql:21`, `server.mjs:494` |

## Instellingen buiten de database

| Naam | Wat | Standaard | Vindplaats |
|---|---|---|---|
| `CF_ACCESS_AUD` (of `config.aud`) | De AUD waarmee de assistent-API de JWT keurt | `config.aud` | `server.mjs:1768`, `assistent/.env.example:3` |
| `ASSISTANT_ALLOWED_EMAILS` | De allowlist van de assistent-API, komma-gescheiden | niet gezet: alleen de eigenaar; leeg: niemand | `assistent/api.mjs:194-197` |
| `ASSISTANT_SESSION_TTL_MIN` | Geldigheid van een sessie in minuten | 60 | `assistent/api.mjs:198` |
| `ASSISTANT_PROPOSAL_TTL_MIN` | Geldigheid van een voorstel in minuten | 10 | `assistent/api.mjs:199` |
| `UREN_URL` | Het adres van het portaal voor beide koppelingen | `http://127.0.0.1:8096` | `mcp.mjs:22`, `mcp-http.mjs:28` |
| `MCP_POORT` | Poort van de koppeling op afstand | 8097 | `mcp-http.mjs:26` |
| `config.json` `mcp.aud` | De AUD van de eigen Access-app van de koppeling op afstand; zonder: alles 503 | geen | `mcp-http.mjs:73-79` |
| geheim `mcp-agent` | Het geheim van de kop `x-dzt-agent`; gezet met `npm run sleutel:mcp` (waarde niet overgenomen) | geen | `mcp-http.mjs:76-77`, `server.mjs:1751-1752`, `package.json:147` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Body van de assistent-API | 16 KB | `assistent/api.mjs:17` |
| Tekst van een bericht | 2000 tekens | `assistent/api.mjs:18` |
| Berichten per minuut per sessie | 30 | `assistent/api.mjs:19` |
| Briefing en agenda per minuut per gebruiker | 60 elk | `assistent/api.mjs:20` |
| Sessies per account | 10 | `assistent/api.mjs:21` |
| Auditregels in het geheugen | 1000 | `assistent/api.mjs:22` |
| Briefing: signalen, doelen, taken, tegels, mail | 10, 6, 15, 9, 5 | `assistent/briefing.mjs:14` |
| Briefing: geheugen per gebruiker, tijdslimiet per bron | 20 s, 8 s | `assistent/briefing.mjs:184` |
| Deal stil: signaal, urgent | 5 dagen, 10 dagen | `assistent/briefing.mjs:118-119` |
| Hartslag van de stroom | 25 s | `scherm/routes.mjs:29` |
| Laatste opdracht bij openen | hooguit 10 minuten oud | `scherm/routes.mjs:26` |
| Opnieuw verbinden in de app | 1 s, verdubbelend tot 60 s | `app.js:3926`, `app.js:3934` |
| Koppeling op afstand: verzoeken | 120 per 10 minuten | `mcp-http.mjs:33` |
| Koppeling op afstand: body | 15 000 000 bytes | `mcp-http.mjs:48` |
| Lokale koppeling: wachttijd per aanroep | 90 s | `mcp.mjs:28`, `mcp-tools.mjs:30` |
| PDF voor import, voor rapport | 6 MB, 10 MB | `mcp.mjs:159`, `mcp.mjs:235` |
| Vraag DZT: vraag | 2 tot 1000 tekens | `vraagdzt/vraag.mjs:116` |
| Vraag DZT: sleutels per vraag, regels per vraag | 5, 3 | `vraagdzt/vraag.mjs:36`, `vraagdzt/vraag.mjs:51` |
| Vraag DZT: artikelen naar de AI | 8 | `vraagdzt/vraag.mjs:138` |
| Vraag DZT: meting | laatste 30 dagen | `vraagdzt/vraag.mjs:166-171` |
| Beslisboom: knopen, knoppen per vraag, tekst per knoop | 60, 2 tot 6, 1500 tekens | `vraagdzt/boom.mjs:12`, `vraagdzt/boom.mjs:40-41` |
| Vraag DZT van oktober: vraag, vragen per dag, context, antwoord | 4 tot 1000 tekens, 20 per persoon per dag, 60000 tekens, 2 tot 8000 tekens | `kantoor/vraag.mjs:30-31`, `kantoor/vraag.mjs:101`, `kantoor/vraag.mjs:163` |
| Vraag DZT van oktober: tijdslimiet van het model | 120 s | `kantoor/vraag.mjs:106` |
| Vraag DZT van oktober: eigen lijst, lijst van de eigenaar | laatste 5, laatste 50 | `kantoor/vraag.mjs:145`, `kantoor/vraag.mjs:156` |
| Beheerscript `scripts/vraag.mjs`: lijst | laatste 50 vragen, zonder tekst | `scripts/vraag.mjs:11` |
| Wat we al weten: eerdere tickets | klaar binnen 365 dagen, hooguit 5 | `vraagdzt/vraag.mjs:221`, `vraagdzt/vraag.mjs:225` |

## Op het toestel

De module bewaart niets op het toestel van de gebruiker. `/api/vraag` van de oudere Vraag DZT staat in `NIET_LOKAAL`: altijd vers (`app.js:5092`). De app van Command houdt alleen in het geheugen het nummer van de laatst getoonde opdracht en waar Terug heen gaat (`app.js:3926`).
