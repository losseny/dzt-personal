# Milestone 1: Het fundament

> **Status:** gepland
> **Klaar als:** een leeg portaal draait op de eigen server, iemand kan inloggen en ziet een menu dat bij zijn rol past, een achtergrondtaak draait en uitrollen, terugrollen en de back-up werken.

**Hoort bij:** [../milestones.md](../milestones.md). **Meetpunt van v1:** commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/milestones.py`.

## Module server

In v1: [server](../../../v1/modules/platform/server/server.md), 47 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| De databaseverbinding en het pakket | 5 | [database-en-pakket.md](server/database-en-pakket.md) |
| Gedeelde hulpfuncties voor de modules | 8 | [gedeelde-hulpfuncties.md](server/gedeelde-hulpfuncties.md) |
| Gedeelde routes van het portaal | 9 | [gedeelde-routes.md](server/gedeelde-routes.md) |
| De server starten en afsluiten | 6 | [proces.md](server/proces.md) |
| Toegang per adres en per rol | 10 | [toegang-per-adres-en-rol.md](server/toegang-per-adres-en-rol.md) |
| Een verzoek veilig afhandelen | 9 | [verzoeken-afhandelen.md](server/verzoeken-afhandelen.md) |

## Module identiteit

In v1: [identiteit](../../../v1/modules/platform/identiteit/identiteit.md), 40 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| Van identiteit naar account | 3 | [account-en-geen-toegang.md](identiteit/account-en-geen-toegang.md) |
| Accounts beheren | 5 | [accounts-beheren.md](identiteit/accounts-beheren.md) |
| Het tweede slot van de eigenaar | 13 | [eigenaarslot.md](identiteit/eigenaarslot.md) |
| Inloggen en uitloggen | 11 | [inloggen.md](identiteit/inloggen.md) |
| Rollen en rechten | 4 | [rollen-en-rechten.md](identiteit/rollen-en-rechten.md) |
| Sloten per adres en per rol | 4 | [sloten-per-adres-en-rol.md](identiteit/sloten-per-adres-en-rol.md) |

## Module achtergrond-en-ai

In v1: [achtergrond-en-ai](../../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md), 33 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| Terugkerende taken op de achtergrond | 11 | [achtergrondtaken.md](achtergrond-en-ai/achtergrondtaken.md) |
| Overzicht van de achtergrond en het gebruik van het AI-model | 3 | [ai-gebruik-en-overzicht.md](achtergrond-en-ai/ai-gebruik-en-overzicht.md) |
| Namen beschermen voordat tekst naar het model gaat | 6 | [privacyfilter.md](achtergrond-en-ai/privacyfilter.md) |
| Pushberichten naar een toestel | 6 | [push.md](achtergrond-en-ai/push.md) |
| De weg naar het AI-model | 7 | [weg-naar-het-ai-model.md](achtergrond-en-ai/weg-naar-het-ai-model.md) |

## Module geheimen-en-koppelingen

In v1: [geheimen-en-koppelingen](../../../v1/modules/platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md), 29 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| Geheimen veilig bewaren | 4 | [geheimen-bewaren.md](geheimen-en-koppelingen/geheimen-bewaren.md) |
| Bestanden in Google Drive | 8 | [google-drive.md](geheimen-en-koppelingen/google-drive.md) |
| Klanten en projecten koppelen aan Notion | 6 | [koppeling-notion.md](geheimen-en-koppelingen/koppeling-notion.md) |
| Sleutels en toestemmingen vastleggen | 11 | [sleutels-vastleggen.md](geheimen-en-koppelingen/sleutels-vastleggen.md) |

## Module uitrol-en-bewaking

In v1: [uitrol-en-bewaking](../../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md), 37 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| Back-up en herstel | 10 | [back-up-en-herstel.md](uitrol-en-bewaking/back-up-en-herstel.md) |
| Hulpmiddelen voor ontwikkelaars | 3 | [ontwikkelhulp.md](uitrol-en-bewaking/ontwikkelhulp.md) |
| De server als dienst starten en herstarten | 6 | [server-starten.md](uitrol-en-bewaking/server-starten.md) |
| Uitrollen en terugrollen | 5 | [uitrollen-en-terugrollen.md](uitrol-en-bewaking/uitrollen-en-terugrollen.md) |
| De eigen voordeur | 2 | [voordeur.md](uitrol-en-bewaking/voordeur.md) |
| De wachter: bewaken en herstellen | 11 | [wachter.md](uitrol-en-bewaking/wachter.md) |

## Module toetsen-en-poorten

In v1: [toetsen-en-poorten](../../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md), 23 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| Poorten voor migraties en datums | 5 | [bouwpoort.md](toetsen-en-poorten/bouwpoort.md) |
| De hoofdtoets | 3 | [hoofdtoets.md](toetsen-en-poorten/hoofdtoets.md) |
| Poort op onveilige SQL en op lekken in afhankelijkheden | 5 | [sql-poort-en-lekken.md](toetsen-en-poorten/sql-poort-en-lekken.md) |
| Een eigen toetsdatabase per run | 4 | [toetsdatabase.md](toetsen-en-poorten/toetsdatabase.md) |
| De toetsketen draaien | 6 | [toetsketen.md](toetsen-en-poorten/toetsketen.md) |

## Module datamodel

In v1: [datamodel](../../../v1/modules/platform/datamodel/datamodel.md), 45 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| De gegevens van kantoor, team en de eigenaar | 7 | [gegevens-kantoor-team-en-eigenaar.md](datamodel/gegevens-kantoor-team-en-eigenaar.md) |
| De gegevens van mail en communicatie | 5 | [gegevens-mail-en-communicatie.md](datamodel/gegevens-mail-en-communicatie.md) |
| De gegevens van het platform | 7 | [gegevens-platform.md](datamodel/gegevens-platform.md) |
| De gegevens van sales en klanten | 8 | [gegevens-sales-en-klanten.md](datamodel/gegevens-sales-en-klanten.md) |
| De gegevens van uren en geld | 7 | [gegevens-uren-en-geld.md](datamodel/gegevens-uren-en-geld.md) |
| De gegevens van tickets en projecten | 4 | [gegevens-werk.md](datamodel/gegevens-werk.md) |
| Het schema van de database bijhouden met migraties | 7 | [migraties.md](datamodel/migraties.md) |

## Module schil

In v1: [schil](../../../v1/modules/schil-en-home/schil/schil.md), 50 functionaliteiten.

| Feature | Functionaliteiten van v1 | Bestand |
|---|---|---|
| Gedeelde bouwstenen voor de schermen | 5 | [bouwstenen.md](schil/bouwstenen.md) |
| Documenten en mails in huisstijl | 10 | [documenten-in-huisstijl.md](schil/documenten-in-huisstijl.md) |
| Feedback geven en de check-in van de week | 3 | [feedback-en-check-in.md](schil/feedback-en-check-in.md) |
| De knoppen in de kopbalk | 7 | [knoppen-in-de-kopbalk.md](schil/knoppen-in-de-kopbalk.md) |
| Offline lezen en werken | 5 | [offline.md](schil/offline.md) |
| Het portaalmenu en de kop | 10 | [portaalmenu-en-kop.md](schil/portaalmenu-en-kop.md) |
| Thema en weergave van alle schermen | 7 | [thema-en-weergave.md](schil/thema-en-weergave.md) |
| Zoeken en Vraag DZT vanuit de kopbalk | 3 | [zoeken-in-de-kopbalk.md](schil/zoeken-in-de-kopbalk.md) |
