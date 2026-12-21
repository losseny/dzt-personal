# Projecten: verschillen tussen documentatie en code

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:2433` (sectie "DZT Werk: projectsoort en Vul aan met AI"): `PROJECTSOORTEN`, zeven soorten | Tien soorten: ook nieuwbouw, levering en tender (`werk/kern.mjs:167-187`, `migraties/1262-projectsoort-tender.sql:3-5`) |
| `CLAUDE.md:2441-2442` en de kop van `werk/aanvulling.mjs:6-8`: naar het model gaan alleen de offerteregels met aantallen, de scope, de soort, de fasenamen en de standaardstappen | De route stuurt ook het laatste bericht van hooguit zes recente mailgesprekken, hooguit 30 dossierregels, hooguit 15 documenttitels en de calculatie (naam en aantal) mee (`werk/projecten.mjs:1052-1073`) |
| `CLAUDE.md:2410`: bij akkoord krijgen kort en lang vijf standaardfases, Care geen | De soort volgt `soortVanOfferte`: een offerte met alleen licentie- of Care Plus-regels wordt `levering` met twee fases (`werk/kern.mjs:195-197`, `werk/kern.mjs:178`, `werk/projecten.mjs:150`) |
| `CLAUDE.md:3093` (sectie "Team-MCP uitgebreid"): `project_log` met de soorten update, besluit, risico, klantcontact, mail, intern; alleen toevoegen | Acht soorten, ook meerwerk en gebeurtenis (`werk/projectlog.mjs:12`, `migraties/1241-projectlog-rapport.sql:4-5`); het vinkje `in_rapport` en `weg` wijzigen achteraf (`werk/projectlog.mjs:74-81`, `werk/projectlog.mjs:65-72`) |
| Kop van `werk/projectlog.mjs:4`: "een regel wijzigt of verdwijnt niet" | De tekst wijzigt niet, maar `in_rapport` wel en een regel van de mailregel kan op `weg` (dan toont het log hem niet meer) (`werk/projectlog.mjs:32`, `werk/projectlog.mjs:65-81`) |
| Kop van `werk/projecten.mjs:4-5` en `werk/projecten.mjs:10`: taken toewijzen, Klaar en "+ Taak" komen pas na de overstap van PRO; tot dan toont de projectpagina ze alleen | De routes voor + Taak, toewijzen, status en Klaar bestaan en worden gebruikt (`werk/projecten.mjs:806-931`, `werk/scherm.js:4131-4141`) |
| Het blad Bewaar als template (`werk/scherm.js:4375`) en het commentaar `werk/scherm.js:4371`: de template komt in de kennisbank in Notion | Sinds 18 november 2026 schrijft de route in `kennis_item` zelf, niet meer in Notion (`werk/projecten.mjs:684`, `werk/projecten.mjs:699`); `CLAUDE.md:1915` zegt hetzelfde als de code |
| Commentaar `werk/projecten.mjs:580`: besluit 3 noemt de leider voor afronden | De code toetst dat niet: iedereen met `werk.gebruiken` kan afronden (`werk/projecten.mjs:581-589`); het commentaar zegt dat zelf |
| `migraties/1046-projectsoort.sql:7-8`: de stappen zijn een afvinklijst, geen eigen taken tot P4 | Sinds `migraties/1054-projecttaken.sql` en `1151` is de stap de enige projecttaak met status, wie, datum en prioriteit (`migraties/1151-projectstap-enige-taak.sql:1`) |
| Kop van `werk/projecttaken.mjs:4`: "Drie regels" | Er volgen vier onderdelen: `importUitLinear`, `naarNotion`, `uitNotion`, `uitwisselen` (`werk/projecttaken.mjs:5-11`) |
| `CLAUDE.md:2433` en `werk/kern.mjs:163`: dezelfde soortenlijst staat in `offertestatus.js` en de toets vergelijkt ze | Niet nagelopen in deze module `[onbekend]` |

**Verplaatst (21 december 2026):** het verschil bij `CLAUDE.md:2822` (sectie "DZT Werk: Service zonder Linear, het teamoverleg en de overdracht": het leiderschap van een project valt buiten de overdracht, terwijl de overdracht de projectleider meeneemt, `werk/overleg.mjs:59-61`, `werk/overleg.mjs:108-109`) hoort met `werk/overleg.mjs` sinds het besluit van Losseny van 21 december 2026 bij Service; zie [verschillen van Service](../service/verschillen-documentatie-en-code.md).
