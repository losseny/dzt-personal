# ASS-26 Een antwoordconcept in Gmail zetten (concept_maken)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet een antwoordconcept klaar op een mailgesprek of bericht, met de handtekening en het citaat; daarna zet hij het in Gmail. Het blijft een concept: versturen kan niet via de koppeling.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). Een rapport als bijlage alleen lokaal (`rapport: true`, `mcp.mjs:274`, `mcp-tools.mjs:141-146`). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:381-382`).
- **Schermen:** geen scherm; daarna tonen met `scherm_toon` blok `concept` (`mcp-tools.mjs:143`).
- **Routes, functie of taak:** tool `concept_maken` (`mcp-tools.mjs:137-170`): `GET /api/project?thread=` (ASS-12), `POST /api/v1/drafts`, `PATCH /api/v1/drafts/:id`, bij een botsing `GET /api/v1/drafts/:id`; tot slot `POST /api/v1/drafts/:id/gmail`.
- **Regels:**
  - Eerst `GET /api/project` om toegang en privé te keuren en het bericht te vinden; geen bericht geeft een fout (`mcp-tools.mjs:149-151`).
  - Ontvangers uit het bericht; `aan` en `cc` hooguit 10 adressen elk; tekst tot 20 000 tekens (`mcp-tools.mjs:144-145`).
  - Een vaste `opdracht_id` voorkomt een tweede concept; bij 409 wordt het bestaande concept genomen als het dezelfde tekst en hetzelfde rapport draagt, anders opnieuw gevuld op de revisie van nu (`mcp-tools.mjs:152-164`).
  - Staat het gevraagde rapport niet als bijlage op het concept, dan gaat er niets naar Gmail (`mcp-tools.mjs:165`).
  - Het antwoord zegt `verstuurd: false` en dat een vorig Gmail-concept in hetzelfde gesprek blijft staan (`mcp-tools.mjs:167-169`).
- **Gegevens:** via DZT Mail.
- **Toets:** `scherm/toets.mjs:160-235` (concept_maken, opdracht_id, rapport, de koppeling op afstand zonder rapport).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `concept_maken` | `mcp-tools.mjs:137` |
