# Assistent en gesprek: regels en grenzen

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module nooit doet

- **Geen tool voor versturen, weggooien of geheimen.** Vast, niet achter een schakelaar (`mcp-tools.mjs:7-9`). De toets controleert dat `mcp-tools.mjs` geen pad met `verstuur`, `discard` of `send`, geen `'DELETE'` en geen geheimenmodule noemt; ook dat de gebruikte paden binnen de agentroutes vallen (`scherm/toets.mjs:301-315`). Er zijn wel tools die iets weghalen zonder die woorden: zie [knelpunten](knelpunten.md).
- **Mail alleen als concept.** Versturen doet de eigenaar zelf (`mcp-tools.mjs:10`, `mcp-tools.mjs:138-139`, `mcp-tools.mjs:167-169`).
- **Een status alleen op het woord van de eigenaar.** `todo_status`, `gesprek_koppelen`, `order_po_koppelen` en `offerte_akkoord` zeggen dat in hun beschrijving (`mcp-tools.mjs:11-12`, `mcp-tools.mjs:299`, `mcp-tools.mjs:310`, `mcp-tools.mjs:359`, `mcp-tools.mjs:373`); de code kan dat niet zelf controleren `[onbekend]`.
- **Privé niet vastleggen.** `leg_vast` en `POST /api/gespreknotities` weigeren met `isPrive` (`mcp-tools.mjs:430`, `scherm/routes.mjs:159`, `scherm/kern.mjs:56`); een privé mailgesprek geeft 403 bij `GET /api/project` (`scherm/routes.mjs:104`); `open_lezen` en `concepten_lezen` laten privé weg (`mcp-tools.mjs:107`, `mcp-tools.mjs:133-134`).
- **Nooit een eindklant.** `GET /api/project` zoekt alleen klanten zonder `via_klant_id` (`scherm/routes.mjs:56-61`, `scherm/routes.mjs:113`).
- **Vraag DZT antwoordt alleen.** Geen bedrag in een offertekaart, geen prijs in een productkaart, geen IP of login (`vraagdzt/vraag.mjs:11-12`, `vraagdzt/vraag.mjs:88-98`); een regel verstuurt niets en wijzigt niets (`vraagdzt/vraag.mjs:59-60`).
- **De oudere Vraag DZT antwoordt alleen.** De prompt zegt dat het model niets doet of voorstelt; het model draait zonder tools en zonder MCP; elke regel met een geldwoord valt uit de context; een vraag met een klant buiten de context van de rol gaat niet naar het model (`kantoor/vraag.mjs:26-27`, `kantoor/vraag.mjs:81`, `kantoor/vraag.mjs:172-176`, `kantoor/motor.mjs:88`; ASS-50).
- **De assistent-API stuurt niets naar buiten.** Bevestigen legt alleen een regel in het geheugen vast; `WRITE` wordt geweigerd (`assistent/api.mjs:5`, `assistent/api.mjs:150`).
- **Fit, Groei en Verbouwing komen niet in de briefing** (`assistent/briefing.mjs:8`).

## Sloten

| Slot | Wat | Vindplaats |
|---|---|---|
| Eigenaar | Scherm-kanaal, `GET /api/project` en de gespreksnotities alleen voor `cc.eigenaar` met het e-mailadres van de eigenaar | `scherm/routes.mjs:30` |
| Agent-account | Alleen `AGENT_ROUTES`, nooit `AGENT_NOOIT`; geen stroom; geen blok `groei`, `leren`, `financien` | `server.mjs:380-393`, `server.mjs:1542`, `scherm/routes.mjs:38`, `scherm/routes.mjs:76` |
| Koppeling op afstand | Alleen het adres van de eigenaar in de Access-JWT; eigen AUD die niet die van de mensen-app mag zijn | `mcp-http.mjs:44`, `mcp-http.mjs:75` |
| Assistent-API | Eigen JWT-keuring en allowlist, vóór de identiteit van Command; niet op de klanthost | `assistent/api.mjs:174-178`, `server.mjs:1316` |
| Vraag DZT | De kring en de stand van `vraagdzt`; regels in de schaduw en aanzetten voor eigenaar en techlead | `vraagdzt/vraag.mjs:61-67` |
| Oudere Vraag DZT | Geen agent; alleen bij `vraag_team` op `schaduw` of `aan`; alle vragen lezen alleen de eigenaar | `kantoor/vraag.mjs:110`, `kantoor/vraag.mjs:153-154` |
| Portaal en stagiair | De routes van Vraag DZT staan in `PORTAAL_PAD`; voor de stagiair op `app.` alleen vragen, duim en boom | `server.mjs:267`, `server.mjs:328` |

## Audit

| Actie | Wanneer | Vindplaats |
|---|---|---|
| `gesprek.vastgelegd` | Een nieuwe gespreksnotitie; details: aantal besluiten en vervolgpunten | `scherm/routes.mjs:168` |
| `vraagdzt.regel.aan` | Een regel aangezet | `vraagdzt/vraag.mjs:187` |
| `vraagdzt.regel.schaduw` | Een regel terug in de schaduw | `vraagdzt/vraag.mjs:187` |
| (geheugen) bevestigd voorstel | Een bevestiging in de assistent-API, zonder inhoud, niet in `audit_event` | `assistent/api.mjs:156` |

## Idempotentie

- De lokale koppeling en `maakApi` sturen bij elke schrijvende aanroep een `Idempotency-Key`; een `opdracht_id` van Claude wordt de sleutel of de markering (`mcp.mjs:27-28`, `mcp-tools.mjs:29`, `mcp-tools.mjs:152`, `mcp-tools.mjs:208`).
- De assistent-API: een herhaalde `client_turn_id` geeft hetzelfde antwoord; een herhaalde bevestiging met dezelfde sleutel ook (`assistent/api.mjs:131-132`, `assistent/api.mjs:152`).
- Een gespreksnotitie die vandaag al bestaat wordt niet opnieuw gemaakt (`scherm/routes.mjs:160-164`).

## Wat er in het log komt

- Assistent-API: alleen een foutcode bij een 500 (`assistent/api.mjs:7`, `assistent/api.mjs:184`).
- Scherm: blok, id en tellingen; nooit onderwerp, naam of tekst (`scherm/routes.mjs:15`, `scherm/routes.mjs:81`, `scherm/routes.mjs:169`).
- Koppeling op afstand: MCP-methode en toolnaam (`mcp-http.mjs:13`, `mcp-http.mjs:57`).
- Vraag DZT: de vraag staat alleen in `vraagdzt_vraag`; in log en audit alleen ids (`vraagdzt/vraag.mjs:12`).
- Oudere Vraag DZT: alleen id, rol en code of lengte; geen audit (`kantoor/vraag.mjs:15`, `kantoor/vraag.mjs:174`, `kantoor/vraag.mjs:180`, `kantoor/vraag.mjs:184`).
