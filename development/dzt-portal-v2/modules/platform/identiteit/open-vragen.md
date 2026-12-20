# Identiteit: open vragen en niet onderzocht

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Staat het tweede slot in productie op `uit`, `schaduw` of `aan`? Zijn er een code-app en passkeys ingeschreven?
- Welke rollen hebben in productie welke rechten (zie de kanttekening in [inventaris/rechten.md](../../../inventaris/rechten.md) en `migraties/1560-techlead-rechten.sql:1-4`)?
- Wordt de Google-login op `app.` en `uren.` nog gebruikt nu het portaal op `portal.` alleen Access kent? Door wie?
- Is stap 3 uit `docs/onderzoek-eigen-login.md` (Access uitzetten) nog de bedoeling?
- Is het agent-account in productie actief?
- Is het de bedoeling dat een beheerder die niet de eigenaar is, accounts alleen op `app.` kan beheren (knelpunt 18)?
- Is het gedrag van de teller van foute pogingen zo bedoeld (knelpunt 11)?
- Hoort `GET /api/audit` (`server.mjs:744`) bij deze module of bij de module server?

Buiten de code:

- De inrichting van Cloudflare: welke Access-apps, policies en identity providers er zijn en wie ze beheert.
- De client bij Google en de ingestelde redirect-URI's.
- De waarden in `config` (de `aud` per adres) en de geheimen `google-web` en `mcp-agent`; of `mcp-agent` en `uren-mcp-agent` dezelfde plek zijn.
- Het plan van het tweede slot en de andere plannen waar de code naar verwijst (`eigenaarslot/slot.mjs:2`): die staan buiten de repo.
- De inhoud van de tabellen `gebruiker`, `rol_permissie`, `gebruiker_uit`, `sessie` en `eigenaar_*` in productie.

Niet onderzocht:

- `klantportaal/login.mjs` en `klantportaal/webauthn.mjs`: de keuring van code-app, herstelcode en passkey waar het tweede slot op leunt.
- `fit/routes.mjs`: `isFitEigenaar`.
- `werk/projectdoc.mjs`: `maakKluis`.
- Of elke regel in de lijsten per adres en per rol nog bij een bestaande route hoort, en of elke route van een schil in de juiste lijst staat.
- De toetsen regel voor regel (zie [toetsen](toetsen.md)).
- De schermen van het portaal, de Uren-app en Werk op een knop Uitloggen of een verwijzing naar `/slot` buiten de zoekopdrachten die in de functionaliteiten staan.
- `mcp-http.mjs` en hoe de koppeling op afstand de kop van het agent-account zet.
- De migraties tussen 003 en 1560 die `rol_permissie` vullen, een voor een.
