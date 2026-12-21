# Afbakening: Platform

> **Status:** besloten (Losseny, 21 december 2026: *"offboarding gaat mee en voor de rest is het goed."*); het voorstel is van Claude

**Hoort bij:** [afbakening.md](afbakening.md). De cijfers komen uit de ontleding van v1; "Knelpunten" uit [../knelpunten-v1/knelpunten-v1.md](../knelpunten-v1/knelpunten-v1.md).

| Module | Functionaliteiten | Knelpunten | Gaat mee? | Portaal | Kernmodule | Waarom |
|---|---|---|---|---|---|---|
| [achtergrond-en-ai](../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md) | 33 | 45 | ja, maar anders | de kern eronder | ja | Het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push. Met 45 knelpunten de module met de meeste. |
| [beveiliging](../../v1/modules/platform/beveiliging/beveiliging.md) | 19 | 19 | ja, zoals het is | algemeen | nee | De securitybot meldt lekken in de software bij klanten. Staat in v1 bij het platform, maar is een functie voor het team. |
| [datamodel](../../v1/modules/platform/datamodel/datamodel.md) | 45 | 18 | ja, maar anders | de kern eronder | ja | V2 krijgt een eigen datamodel ([overgang.md](../overgang.md), besluit 1). De 349 tabellen van v1 zijn de bron voor het verhuizen van de gegevens. |
| [geheimen-en-koppelingen](../../v1/modules/platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md) | 29 | 21 | ja, maar anders | de kern eronder | ja | De geheimenstore van v1 hangt aan Windows. De koppeling met Notion is een twijfelgeval: Dennie wil Notion opzeggen. |
| [identiteit](../../v1/modules/platform/identiteit/identiteit.md) | 40 | 19 | ja, maar anders | de kern eronder | ja | Inloggen en rechten voor alle drie de portalen, Neryx en de agents. De eigenaar wordt een rol in plaats van een e-mailadres in de code. De inlogdienst is uitgesteld ([inloggen.md](../inloggen.md)). |
| [samenwerking](../../v1/modules/platform/samenwerking/samenwerking.md) | 21 | 21 | deels | ontwikkeling | nee | Drie soorten: de release notes (gaan mee, in het ontwikkelportaal), de publicatieroute voor Codex en de werkregels en documentatie van v1 (geen functionaliteit). Besloten: de release notes gaan mee in het ontwikkelportaal. Open: of Codex in v2 nog meewerkt. |
| [server](../../v1/modules/platform/server/server.md) | 47 | 27 | ja, maar anders | de kern eronder | ja | V1 bouwt de server, de router en het uitleveren van bestanden zelf. In v2 doet het raamwerk dat; wat blijft zijn de regels per adres en per rol. |
| [toetsen-en-poorten](../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md) | 23 | 19 | ja, maar anders | de kern eronder | ja | De toetsen en poorten van v1 zijn eigen scripts. V2 krijgt de toetsen van de gekozen techniek; de poorten (geen onveilige SQL, een terugscript per migratie) blijven als regel. |
| [uitrol-en-bewaking](../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md) | 37 | 30 | ja, maar anders | de kern eronder | ja | Starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem. |
