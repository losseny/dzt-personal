# HR en offboarding: verschillen tussen documentatie en code

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `migraties/1323-hr.sql:23`: status alleen waar het iets betekent (leerdoel, actie, afspraak) | Elk item krijgt een status; zonder status `open`, bij plus en min `klaar` (`hr/routes.mjs:116`); het venster toont het veld Status bij elke map (`portaal/portaal.js:2685`, `portaal/portaal.js:2691`) |
| Commentaar `hr/cijfers.mjs:4`: de cijfers gaan nooit naar een model | `hr_lezen` geeft de cijfers aan Claude in het eigen gesprek van de eigenaar (`mcp-tools.mjs:657`, `mcp-tools.mjs:667`) |
| Commentaar `hr/routes.mjs:2` en `mcp-tools.mjs:642`: een map met Dossier, Leerdoelen, Afspraken, Gesprekken, Acties en Documenten | Er zijn acht mappen, ook Pluspunten en Minpunten (`hr/kern.mjs:8-9`); `hr/routes.mjs:9` noemt ze wel |
| Commentaar `offboarding/scherm.js:1`: geen namen in dit bestand | De kolomnamen van de matrix bevatten een naam (`offboarding/scherm.js:44-45`); ook `app.js:554` noemt een naam in de omschrijving (namen niet overgenomen). `CLAUDE.md:1849-1850` zegt dat de naam alleen in het antwoord van de server staat, nooit in `scherm.js` of `app.js` |
| `CLAUDE.md:1842`: scherm `#offboarding` onder Meer | In het overzicht van Command onder Team (`app.js:550-554`) en in het portaalmenu onder Team (`dzt-schil.js:690`); of er ook een lijst Meer is, is niet nagekeken `[onbekend]` |
| `CLAUDE.md:1864-1865`: de push komt van de geplande taak voortgangscheck van de offboarding | In de `.mjs`- en `.js`-bestanden van de repo niet gevonden `[alleen documentatie]` |

Niet als verschil gevonden in de gelezen secties: de bron, het lezen, het schrijven van het vinkje, het stoplicht, de toegang en `NIET_LOKAAL` in `CLAUDE.md:1845-1865` komen overeen met `offboarding/kern.mjs`, `offboarding/routes.mjs` en `offboarding/scherm.js`. `docs/FRONTEND_BACKEND_CONTRACT.md:195` over `contract_min` en `verlofrecht_min` komt overeen met `hr/kern.mjs:44-45`. `CLAUDE.md` heeft geen eigen sectie over HR; alleen vermeldingen (`CLAUDE.md:2034`, `CLAUDE.md:3533`, `CLAUDE.md:3858-3859`).
