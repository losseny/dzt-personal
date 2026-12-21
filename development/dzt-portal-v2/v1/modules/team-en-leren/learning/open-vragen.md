# Learning: open vragen en niet onderzocht

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staan `learning`, `learning.push`, `learning.push.schaduw`, `learning.kennis.bijlagen` en `learning.kennis.export` in productie aan? De migraties geven alleen de beginwaarde.
2. Hoe is het profiel op route `basis` gezet, als de opdrachtregel `basis` weigert (`scripts/learning.mjs:43`)?
3. Hoeveel profielen, losse opdrachten en stages zijn er in gebruik? Zijn de losse opdrachten in de code nog actueel?
4. Is de laatste import uit Notion gedraaid en staan er nog artikelen met verlies (bestanden, video, ingesloten pagina's)?
5. Hoe gaan de flags voor bijlagen en export aan? In `scripts/learning.mjs` staat er geen opdracht voor.
6. Moet finance de kennisbank via het portaal of de API kunnen lezen? De routes laten het toe, het menu niet (zie [verschillen](verschillen-documentatie-en-code.md)).
7. Is de tekst van Week 0 en de onboarding (Notion, Harvest, namen) nog wat nieuwe collega's moeten lezen?

## Buiten de code

- De lijst e-mailadressen van de Access-app van `learning.dztechnologies.dev` en het portaal.
- Hoe vaak de batch draait en hoeveel stukken afvallen; de logs zijn niet gezien.
- Of de AI-controle in productie blijft hangen op `{"bezig": true}`.

## Niet onderzocht

- `dzt-schil.js` (de offline-hulp `dztOffline`, het menu): alleen de regels over Learning gezocht.
- `groei/leren.mjs`, `groei/route.mjs` en de routes `/api/leren` en `/api/groei` (Privé).
- `werk/stagepool.mjs`, `werk/routes.mjs` (`mijnWerk`), `werk/spiegel.mjs`, `werk/lezers.mjs` (Service).
- `team/jedag.mjs` buiten de regels die Learning raken (Profiel en team).
- `urenmcp/mcp.mjs` en `urenmcp/kenniszoek.mjs` buiten de kennistools (Team-MCP).
- `push.mjs`, `ai-route.mjs`, `privacyfilter.mjs`, `achtergrond.mjs` buiten de regels over Learning (Achtergrond en AI).
- `factuur_pdf.mjs` (`maakPdf`).
- De inhoud van de routes, Week 0, de losse opdrachten en de stage als lesstof: alleen de structuur.
- De svg's in `learning/beelden/`.
- Elke bewering in `learning/toets.mjs`: alleen de kopregels van de blokken.
- De plannen in `plannen/` buiten de repo.
