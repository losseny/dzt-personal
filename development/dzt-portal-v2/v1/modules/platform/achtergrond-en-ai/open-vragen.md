# Achtergrond en AI: open vragen en niet onderzocht

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat alleen een mens kan beantwoorden

1. Op welke stand staat de AI-route in productie: `max`, `api`, `bedrock` of `uit`? De code begint zonder rij op `max` (`ai-route.mjs:45`, `ai-route.mjs:115`).
2. Op welke stand staat het privacyfilter in productie? `CLAUDE.md:1070` zegt in de schaduw; de code begint zonder rij op `uit` (`privacyfilter.mjs:187`, `privacyfilter.mjs:239`). Is de week schaduw met de steekproef met de hand gedaan (`privacyfilter.mjs:11-12`)?
3. Staat de vlag `cc.push.vraag` in productie aan (`migraties/117-push-vraag.sql:24-25` begint op uit)? Wie krijgt de vraag-push dan in de praktijk, nu de eigenaar is uitgesloten (`server.mjs:1907`)?
4. Zijn er sleutels voor de routes `api` en `bedrock` bewaard en zijn de Bedrock-id's van de modellen bevestigd (`ai-route.mjs:26-28`)?
5. Is de oefendag zonder model waar `CLAUDE.md:3960` over spreekt gehouden of gepland?
6. Wie hoort de stand van de route en het filter te mogen zetten? In v1 is dat wie een opdrachtregel op de server heeft (`ai-route.mjs:193`, `privacyfilter.mjs:251`).

## Wat buiten de code ligt

7. Bestaat de rij `ai.route` in de tabel `instelling` in productie, gezien de controle op de sleutel in `migraties/011-facturen.sql:17`? Is die controle in productie anders dan in de migratie?
8. Hoe lang wordt het serverlog met de regels `ai-meting` bewaard? Het commentaar noemt een termijn (`achtergrond.mjs:95`); de instelling van het log is niet gelezen.
9. Wat stuurt de CLI naast de prompt mee naar de leverancier en waar wordt het verwerkt? Dat staat niet in de repo.
10. Wat doet de CLI met de configuratiemap `dzt-ai-api` in de tijdelijke map als die niet bestaat of is opgeruimd (`ai-route.mjs:58`)?
11. Welke taken staan in productie rood of oranje en hoe vaak komt de time-out van een ronde voor? De stand staat alleen in de database van productie (`instelling`, sleutel `achtergrond`).
12. Hoeveel toestellen zijn er aangemeld en hoeveel zijn verlopen? Dat staat alleen in `push_toestel` in productie.

## Niet onderzocht

13. De code van de startfuncties in de andere modules is alleen gelezen op de regels met `filterStap`, `metRoute`, `modelVoor`, `foutSoort` en `telModel`. Niet nagelopen: of elke startfunctie `terug` en `deel` op elk antwoord toepast en wat elke aanroeper met de code `ai_uit` doet.
14. De 85 aanroepen van `elke(` in `server.mjs` zijn niet een voor een gelezen; of elke soort in `SOORT` klopt met de ronde is niet nagelopen. Of er buiten `server.mjs` en `kantoor/motor.mjs` nog taken met `elke` worden aangemeld is niet onderzocht.
15. De aanroepers van `stuurPush`, `stilUur` en `werkStil` zijn alleen op hun import en aanroep gelezen: niet of ze `verlopen` en `laatst_ok` bijwerken en niet welk budget of welke vlag ze zelf hanteren.
16. De toetsblokken buiten de drie eigen bestanden (`mail/toets.mjs`, `locatie/toets.mjs`, `regels/toets.mjs`, `chat/toets.mjs`, `werk/toets-troubleshoot.mjs`) zijn alleen op de kop van het blok gelezen.
17. `geheimen.mjs`, `db.mjs` en `hulp.mjs` zijn niet gelezen; hoe de rol `eigenaar` van de database verschilt van de runtime-rol hoort bij een andere module.
18. `docs/` is doorzocht op de namen van de vier bestanden en van de route; gelezen zijn alleen de regels die dat opleverde (`docs/handboek/moduleoverzicht.md:26-35`, `docs/handboek/storingsdraaiboek.md:186-198`, `docs/FRONTEND_BACKEND_CONTRACT.md:96-110`, `docs/plan-locatie-assistent.md:195-219`, `docs/mega-prompt-vm.md:8-67`, `docs/mail/IMPLEMENTATIESTATUS.md:163`). De plannen waar de code naar verwijst (`plannen/privacyfilter-ai-23nov.md`, `plannen/iso27001-met-ai-27nov.md`, `plannen/ai-onafhankelijk-19dec.md`) staan buiten de repo.
19. De reguliere uitdrukkingen van het filter zijn gelezen en niet met eigen invoer uitgeprobeerd; de kopie van de repo is alleen gelezen en er is niets uitgevoerd.
20. Of `GET /api/achtergrond` ergens een toets heeft, is alleen in de gelezen delen van `toets.mjs` nagegaan.
