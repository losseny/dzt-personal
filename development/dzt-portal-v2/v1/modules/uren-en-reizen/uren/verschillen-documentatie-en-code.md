# Uren: verschillen tussen documentatie en code

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:1698`: plus Uren opent eerst de voorstellen (`urenSheet`) | Plus Uren opent meteen het formulier; de voorstellen laden erboven als strook. `urenSheet` opent via de knop Alle voorstellen en vanaf Open (`app.js:706-707`, `app.js:1035`, `app.js:7749`) |
| `CLAUDE.md:2162` en het commentaar op `uren.mjs:71`: een ticket hoort bij dat project, of zonder project bij dezelfde klant | Een ticket zonder project en zonder klant wordt ook geaccepteerd (`uren.mjs:93`). De keuzelijst toont zonder project alleen tickets van dezelfde klant (`urenapp/routes.mjs:171`) |
| `CLAUDE.md:2161`: één schrijver, `koppelTaak` | `POST /api/urenstuk` schrijft bij vervangen zelf in `werk_uur` en `projectstap_uur` (`urenapp/routes.mjs:157-158`); de timer schrijft zelf in `werk_uur` (`uren.mjs:907`) |
| `CLAUDE.md:211` en `uren.mjs:4-5`: tarieven lezen met `tarief.lezen` (admin en finance) | Rechten die met `tarief.` beginnen blijven alleen bij het account van de eigenaar (`server.mjs:321-322`, `server.mjs:524`) |
| `CLAUDE.md:205`: `uur.goedkeuren` voor admin en manager | Ook de rol techlead krijgt `uur.goedkeuren` (`migraties/1560-techlead-rechten.sql:28`) |
| `CLAUDE.md:216`: agenda alleen suggesties; commentaar `uren.mjs:934`: nooit automatisch boeken | Twee automaten schrijven uren uit de agenda (`uren.mjs:547`, `uren.mjs:717`); `CLAUDE.md:333` beschrijft de eerste wel |
| `CLAUDE.md:219`: de schakelaar `DZT_UREN_MEESCHRIJVEN` voor de geplande taak `harvest-week-invullen` | Niet gevonden in de `.mjs`-, `.js`-, `.json`- en `.py`-bestanden van de repo; alleen een verwijzing naar de taak in `mcp.mjs:6` `[alleen documentatie]` |
| `docs/module-1-uren-opdracht.md:31`: instelbaar of iemand zijn eigen uren mag goedkeuren | Niet instelbaar: vast in de code, met de eigenaar als enige uitzondering (`uren.mjs:771`, `uren.mjs:828`) |
| Commentaar `urenapp/urenapp.js:4`: twee schermen | Drie eigen schermen en drie uit andere modules (`urenapp/urenapp.js:1620`, `urenapp/urenapp.js:1653-1654`) |
| Commentaar `urenapp/routes.mjs:9`: wie `uur.alle.lezen` heeft ziet iedereen plus de feedback | De feedback komt alleen mee voor de eigenaar (`urenapp/routes.mjs:271`) |
| Commentaar `migraties/029-uren-assistent.sql:9`: sleutels `agenda:`, `mail:`, `linear:` | Ook `dagplan:` en `reis:` (`uren.mjs:988`) |
| `urenapp/urenapp.js:1301` verwacht `weggevallen` in het antwoord van Zeg het | De server geeft alleen `voorstellen` terug (`urenapp/routes.mjs:304`) |

Niet als verschil gevonden in de gelezen secties: de weekroute, de timer, de import, de reisrij, offline en de assistent komen op de gelezen punten overeen met de code.
