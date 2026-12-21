# Roadmap: de milestones

> **Status:** besloten (Losseny, 21 december 2026: *"nee akkoord"* op de vraag of er iets anders moest); het voorstel is van Claude en de features zijn geschreven door twaalf schrijvers (AI-agents, model Opus)

**Hoort bij:** [../roadmap.md](../roadmap.md). Dit is stap 6 van het plan van aanpak.

**Meetpunt van v1:** commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/milestones.py`.

Een milestone is een bak met gerelateerde features, met een zin die zegt wanneer hij af is. Een feature staat onder een milestone en noemt de functionaliteiten van v1 die hij vervangt, als code met titel ([../uitgangspunten.md](../uitgangspunten.md), besluiten 9 en 10). De tasks komen in GitHub Projects als het werk aan een feature begint (besluit 11).

| # | Milestone | Klaar als | Modules van v1 | Features | Functionaliteiten van v1 |
|---|---|---|---|---|---|
| 1 | [Het fundament](m01-fundament/m01-fundament.md) | Een leeg portaal draait op de eigen server, iemand kan inloggen en ziet een menu dat bij zijn rol past, een achtergrondtaak draait en uitrollen, terugrollen en de back-up werken | server, identiteit, achtergrond-en-ai, geheimen-en-koppelingen, uitrol-en-bewaking, toetsen-en-poorten, datamodel, schil | 47 | 304 |
| 2 | [Klanten en projecten](m02-klanten-en-projecten/m02-klanten-en-projecten.md) | Het team in v2 klanten, contactpersonen, projecten en projecttaken kan bekijken en bijhouden | klanten, projecten | 15 | 90 |
| 3 | [Uren](m03-uren/m03-uren.md) | Het team zijn uren in v2 schrijft, indient en laat goedkeuren | uren | 9 | 46 |
| 4 | [Service](m04-service/m04-service.md) | Een ticket in v2 binnenkomt, wordt opgepakt en afgehandeld, ook vanuit de supportmail | service, werk-scherm | 16 | 95 |
| 5 | [Facturen](m05-facturen/m05-facturen.md) | Een factuur in v2 wordt gemaakt uit uren en offertes, met doorlopende nummers en naar de klant gaat | facturen | 7 | 29 |
| 6 | [Home, zoeken en de koppeling voor agents](m06-home-en-koppeling/m06-home-en-koppeling.md) | Het team in v2 begint op Home, kan zoeken en meldingen ziet; een agent met een rol kan via de koppeling lezen en schrijven wat die rol mag | home, zoeken-en-inbox, uren-mcp | 31 | 175 |
| 7 | [De overname van v1: de kern](m07-overname-kern/m07-overname-kern.md) | De kernmodules in v2 draaien met de gegevens uit v1 en in v1 uit staan | geen: nieuw werk | 4 |  |
| 8 | [Rond de uren: ritten, declaraties, verlof en payroll](m08-rond-uren/m08-rond-uren.md) | Ritten, bonnen, verlof en de uren voor het salarisbureau in v2 lopen | ritten-en-reiskosten, declaraties, verlof, payroll | 18 | 85 |
| 9 | [Rond de projecten: documenten, uitvoering en verslagen](m09-rond-projecten/m09-rond-projecten.md) | De documentatie, de uitvoering en de verslagen van een project in v2 staan | project-documenten, project-uitvoering, verslag-en-opnames | 23 | 126 |
| 10 | [Mijn DZT, Care en de telefoon](m10-mijn-dzt/m10-mijn-dzt.md) | Een klant in Mijn DZT van v2 inlogt en ziet wat hij in v1 zag; Care en wie belt er lopen in v2 | klantportaal, care, rinkel | 19 | 102 |
| 11 | [Sales](m11-sales/m11-sales.md) | Kansen, offertes, orders en inkooporders in v2 lopen | kansen, offertes, orders-en-po | 19 | 110 |
| 12 | [Geld](m12-geld/m12-geld.md) | Bank, AMEX, inkoopfacturen en het bedrijfsoverzicht in v2 lopen | bank-en-amex, inkoop, bedrijf | 16 | 63 |
| 13 | [Mail](m13-mail/m13-mail.md) | DZT Mail in v2 de mailboxen leest, weegt, concepten klaarzet en mail tot werk maakt | mail-kern, mail-weging-en-concepten, mail-naar-werk, gedeeld-uit-whatsapp | 24 | 148 |
| 14 | [Chat en teambord](m14-chat/m14-chat.md) | Het team in v2 chat op het niveau dat in de roadmap is afgesproken en het teambord werkt | chat-en-teambord | 6 | 27 |
| 15 | [De dag, het Kantoor en de assistent](m15-dag-en-assistent/m15-dag-en-assistent.md) | De schermen van Command in het algemene portaal staan, de admin-agent het Kantoor heeft opgevolgd en notities, regels en ketens in v2 lopen | command, vandaag-en-dag, kantoor-motor, kantoor-hulp, assistent-en-gesprek, notities, regels-en-ketens, werknemers-en-locatie | 58 | 327 |
| 16 | [Team en leren](m16-team-en-leren/m16-team-en-leren.md) | Profiel, team, Learning, HR en de securitybot in v2 lopen | profiel-en-team, learning, hr-en-offboarding, beveiliging | 20 | 122 |
| 17 | [Marketing en de onderdelen van de eigenaar](m17-marketing-en-eigenaar/m17-marketing-en-eigenaar.md) | Marketing, de Content Hub en de onderdelen die alleen van de eigenaar zijn in v2 staan, afgeschermd met rollen en rechten | marketing-en-content, prive | 17 | 76 |
| 18 | [Het ontwikkelportaal](m18-ontwikkelportaal/m18-ontwikkelportaal.md) | Release notes en feedback in het ontwikkelportaal staan en milestones, features en tasks daar worden bijgehouden in plaats van in GitHub Projects | samenwerking | 4 | 21 |
| | **Totaal** | | 53 | **353** | **1946** |

Niet in een milestone: harvest-en-overstap, notion-archief (de gegevens verhuizen mee, de functionaliteit niet; [../afbakening/afbakening.md](../afbakening/afbakening.md)).

## Controle

- Functionaliteiten van v1 die meegaan: **1946**. Bij precies één feature: **1946**.
- Bij geen feature: **0**. Bij meer dan één feature: **0**. Genoemd maar onbekend in v1: **0**.

De lijsten staan in [controle.md](controle.md).
