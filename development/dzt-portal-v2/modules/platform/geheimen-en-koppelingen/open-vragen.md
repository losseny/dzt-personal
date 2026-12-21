# Geheimen en koppelingen: open vragen en niet onderzocht

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Staat `crm.postgres` in productie aan? Is de leessleutel van Notion (`notion-lezen`) dan nog nodig of al ingetrokken?
- Wordt het tabblad Koppelingen nog gebruikt nu Klanten en Projecten uit PostgreSQL kunnen komen? Door wie?
- Welke geheimen staan in productie in de store? Welke namen uit [gegevens](gegevens.md) zijn niet meer in gebruik?
- Waar komt het geheim `notion-cc` vandaan? In de repo is geen plek gevonden die het schrijft.
- Wie buiten de eigenaar kan en mag de sleutelscripts draaien op de server?
- Deelt de store de map echt met het Command Center, zoals het commentaar zegt (`geheimen.mjs:1-2`)? Wat betekent dat voor een v2 naast v1?
- Bestaat het geheim `uren-mcp-agent` in productie en staat "Claude (agent)" in Beheer op Actief? Wordt de MCP op afstand (`mcp-http.mjs`) gebruikt?
- Is het de bedoeling dat een klant of project dat niet actief is automatisch wordt gekoppeld (zie [knelpunten](knelpunten.md), punt 10)?

Buiten de code:

- De stand van de tabellen `externe_ref` en `externe_bron` in productie: hoeveel koppelingen er zijn, hoeveel met de hand en of er nog rijen van het type `deal` staan.
- Welke toestemmingen bij Google nog geldig zijn en met welke scope.
- De jaren bij de datums 30 september, 9 oktober en 14 oktober in het commentaar (`geheimen.mjs:6`, `geheimen.mjs:8`, `drive.mjs:59`).

Niet onderzocht:

- `klanten/crm-db.mjs`: wat `crmAan`, `isCrmBron` en `leesCrm` doen en welke bronnen zij herkennen.
- Hoe de aanroepers van `drive.mjs` en van de store met een fout omgaan (`backup.mjs`, `agenda.mjs`, `gmail.mjs`, `amex/amex.mjs`, `docmap/docmap.mjs`, `documenten/routes.mjs`, `marketing/routes.mjs`).
- De sleutelscripts van andere modules (`scripts/mail.mjs`, `agenda.mjs --aanmelden`, `agenda.mjs --web`, `setup.mjs`).
- De mutatielaag van `server.mjs` (idempotentie, transactie, sloten per host en rol) buiten de genoemde regels.
- De toetsblokken in `portaal/toets.mjs`, `orders/toets.mjs`, `sales/toets.mjs` en `klanten/toets-crm.mjs`.
- De toetsblokken met een proefgeheim voor het agent-account (`scherm/toets.mjs:322`, `werk/toets.mjs:343`, `orders/toets.mjs:394`) en het scherm Beheer met de schakelaar Actief.
- Niets is uitgevoerd: alle beschrijvingen komen uit het lezen van de code.
