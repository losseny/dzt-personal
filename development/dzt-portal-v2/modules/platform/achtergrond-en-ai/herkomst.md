# Achtergrond en AI: herkomst

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Besluiten en uitspraken zoals ze in de bron staan. Een plan in `plannen/` staat buiten de repo en is niet gelezen. Staat er niet bij wie, dan `[onbekend]`.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | Dennie | besluit | Web push "Gevraagd aan jou": alleen naar eigen toestellen, stil buiten 08-20, één melding per gesprek per versie, de tekst nooit in een log | `migraties/117-push-vraag.sql:1-2` |
| 15 oktober 2026 | `[onbekend]` (review, punt T-11) | regel | Elke timer van de server loopt via `elke`; stil falen wordt zichtbaar in Instellingen, Achtergrond | `achtergrond.mjs:2-4`, `CLAUDE.md:1040-1044` |
| 15 oktober 2026 | `[onbekend]` (review, punt T-12) | regel | Opruimen van bonnen na 90 dagen en van verlopen sessies | `achtergrond.mjs:269`, `CLAUDE.md:1067-1068` |
| 20 oktober 2026 | Dennie | gezegd | *"ok ik wil nog 1 stap verder, location based. dattie weet wanneer ik thuis ben of op kantoor of waar dan ook"*; daaruit de rust in `werkStil` | `CLAUDE.md:1101-1103`, `push.mjs:102-106` |
| 22 oktober 2026 | `[onbekend]` | regel | Hooguit twee knoppen in een melding (leidraad punt 15); de eigenaar krijgt zijn vragen in de bundels en niet als losse push (`zonderEigenaar`) | `push.mjs:67-68`, `push.mjs:115` |
| 29 oktober 2026 | `[onbekend]` | regel | De reden `stil` (loopt niet meer) en de soort per taak | `achtergrond.mjs:118-120`, `achtergrond.mjs:190` |
| 30 oktober 2026 | `[onbekend]` (root-CLAUDE.md, "Regel of denk-taak") | regel | Per automatisering de soort, de kosten en de laatste ronde; de uitkomst, de reeks en de telling van het model | `achtergrond.mjs:17-25`, `achtergrond.mjs:83-86` |
| 23 november 2026 | Dennie | besluit | *"Ja, meten"*: per aanroep één regel met alleen getallen in het serverlog | `achtergrond.mjs:92-95` |
| 23 november 2026 | Dennie | gezegd | *"als ik er op klik kom ik niet op die taak of melding uit"*; daarom heeft een melding van Command het volledige adres | `push.mjs:17-19` |
| 24 november 2026 | Dennie | gezegd | *"er gaan nog steeds dingen naar dzt command, dat moeten we echt uitfaseren"*; sinds 3 december 2026 wijst de link naar `/command` in het portaal | `push.mjs:20-21` |
| 24 november 2026 | Dennie | besluit | Het privacyfilter: *"een tussenlaag tussen data van derden en claude"* en op het voorstel voor het kleine filter in de schaduw *"Ja, bouw het"* | `privacyfilter.mjs:2-3`, `CLAUDE.md:1072` |
| 24 november 2026 | `[onbekend]` | regel | Het filter gaat pas aan na een Ja van Dennie, na een week schaduw en een steekproef met de hand | `privacyfilter.mjs:11-12`, `CLAUDE.md:1087-1088` |
| 27 november 2026 | `[onbekend]` (plan `plannen/iso27001-met-ai-27nov.md`) | regel | De AI-route met Bedrock in de EU | `ai-route.mjs:2`, `ai-route.mjs:11`, `server.mjs:1748` |
| 3 december 2026 | `[onbekend]` | waarneming | Een ronde die nooit eindigde blokkeerde zijn taak tot de herstart; daarna de time-out, de eerste ronde bij een lang interval en de verschuiving van de eerste tik | `achtergrond.mjs:5-8`, `achtergrond.mjs:197-198` |
| 3 december 2026 | `[onbekend]` | regel | Een gevraagde route zonder sleutel valt terug op `max`, met één regel in het log | `ai-route.mjs:123` |
| 19 december 2026 | Dennie | gezegd | *"Niet afhankelijk van AI, wel gebruik van AI"* | `CLAUDE.md:3939` |
| 19 december 2026 | Dennie | besluit | *"Bouw alles volgens advies"* op het onderzoek `plannen/ai-onafhankelijk-19dec.md`: de stand `api`, de terugval, de stand `uit`, `legVast` | `ai-route.mjs:8-9`, `CLAUDE.md:3939-3940`, `achtergrond.mjs:262-265` |
| 19 december 2026 | `[onbekend]` | waarneming | Gemeten met CLI 2.1.333: met een API-sleutel en de login op dezelfde computer gebruikt de CLI de login; daarom een eigen lege configuratiemap | `ai-route.mjs:54-56` |
| 20 december 2026 | `[onbekend]` | regel | `foutSoort` leest alleen de foutregel; het oude patroon gaf te vaak `limiet` | `ai-route.mjs:37-39` |
| 20 december 2026 | `[onbekend]` | regel | Taken die hun periode vooraf vastleggen draaien niet in de stand `uit` | `achtergrond.mjs:57-58` |
| 20 december 2026 | `[onbekend]` (verbeterpunt 33) | regel | Wekken in plaats van peilen: `wek` en `wekNa` | `achtergrond.mjs:203-204`, `CLAUDE.md:1045-1048` |

Push is volgens het commentaar overgenomen uit een eerdere codebasis (`ketting-cc`) (`push.mjs:2-3`); die bron is niet gelezen.
