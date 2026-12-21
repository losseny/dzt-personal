# Roadmap: de afbakening per module

> **Status:** voorstel (Claude, 21 december 2026); nog door te nemen met Losseny; tien vragen over elf modules met twijfel
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [../roadmap.md](../roadmap.md). Dit is stap 3 van het plan van aanpak.

**Waarom dit bestand bestaat:** eis 1 zegt dat v2 alles kan wat v1 kan. Per module moet vaststaan of hij meegaat, in welk portaal hij
komt en of hij een kernmodule is. Losseny, 21 december 2026: *"deze manier is goed, maar ik denk dat jij dit zelf kan doen toch?? En
bij lastige gevallen of twijfelachtige gevallen vragen aan mij?? En als je klaar ben doornemen??"*

**Hoe gemaakt:** Claude vulde per module vier velden in op grond van de ontleding van v1, de eisen en de besluiten in de roadmap. Alles
is een voorstel tot Losseny het heeft doorgenomen.

## De velden

| Veld | Keuzes |
|---|---|
| Gaat mee? | ja, zoals het is / ja, maar anders / samenvoegen (geen eigen module meer) / niet / twijfel (vraag aan Losseny) |
| Portaal | algemeen / Mijn DZT / ontwikkeling / de kern eronder ([../drie-portalen.md](../drie-portalen.md)) |
| Kernmodule | ja / nee / twijfel. Kernmodules zitten in v2 voordat v1 wordt overgenomen ([../overgang.md](../overgang.md), besluit 4) |

## Uitkomst

| Gaat mee? | Modules | Functionaliteiten |
|---|---|---|
| ja, zoals het is | 21 | 649 |
| ja, maar anders | 21 | 983 |
| samenvoegen | 2 | 73 |
| niet | 0 | 0 |
| twijfel | 11 | 271 |
| **Totaal** | **55** | **1976** |

Geen enkele module valt in het voorstel helemaal af; wat afvalt zit in de twijfelgevallen.

| Portaal | Modules |
|---|---|
| algemeen | 42 |
| Mijn DZT | 1 |
| ontwikkeling | 2 |
| de kern eronder | 10 |

## Per domein

| Domein | Modules | Bestand |
|---|---|---|
| Command, Kantoor en assistent | 9 | [command-kantoor-en-assistent.md](command-kantoor-en-assistent.md) |
| Geld | 4 | [geld.md](geld.md) |
| Klanten | 4 | [klanten.md](klanten.md) |
| Mail en communicatie | 5 | [mail-en-communicatie.md](mail-en-communicatie.md) |
| Marketing | 1 | [marketing.md](marketing.md) |
| Platform | 9 | [platform.md](platform.md) |
| Alleen de eigenaar (privé) | 1 | [prive.md](prive.md) |
| Sales | 3 | [sales.md](sales.md) |
| Schil en Home | 4 | [schil-en-home.md](schil-en-home.md) |
| Team en leren | 2 | [team-en-leren.md](team-en-leren.md) |
| Uren en reizen | 7 | [uren-en-reizen.md](uren-en-reizen.md) |
| Werk (Service, Projecten, Dev) | 6 | [werk.md](werk.md) |

## Voorstel voor de kernmodules

14 modules, samen 644 functionaliteiten. Dit zijn de modules waar de rest op leunt of die het team elke dag gebruikt.

| Module | Waarom een kernmodule |
|---|---|
| server | V1 bouwt de server, de router en het uitleveren van bestanden zelf. |
| identiteit | Inloggen en rechten voor alle drie de portalen, Neryx en de agents. |
| achtergrond-en-ai | Het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push. |
| geheimen-en-koppelingen | De geheimenstore van v1 hangt aan Windows. |
| uitrol-en-bewaking | Starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem. |
| toetsen-en-poorten | De toetsen en poorten van v1 zijn eigen scripts. |
| datamodel | V2 krijgt een eigen datamodel ([overgang.md](../overgang.md), besluit 1). |
| schil | Het menu, het thema en de offline-hulp. |
| home | Het beginscherm van het portaal. |
| uren | De eerste module van v1 en dagelijks in gebruik. |
| uren-mcp | De 68 tools waarmee Claude voor het team in het portaal werkt. |
| service | Tickets en support. |
| projecten | Projecten en projecttaken; veel andere modules hangen eraan. |
| klanten | Klanten, contactpersonen en de klantkaart: bijna elke module leest ze. |

Twijfel: `facturen` en `mail-kern` (zie twijfelgeval 10).

## Twijfelgevallen: vragen aan Losseny

| # | Vraag | Modules | Wat Claude zou doen |
|---|---|---|---|
| 1 | Gaan de privé-onderdelen van Dennie mee naar v2: Groei, Fit, Verbouwing en Financiën? Strategie is van het bedrijf. | prive | Strategie mee; de vier privé-onderdelen niet in het bedrijfsportaal. Dit raakt Dennie persoonlijk |
| 2 | Gaan de hulpmiddelen mee die voor één persoon zijn gebouwd: de idee-recorder, de stemnotities, de Wispr-lezer, gedeeld uit WhatsApp, de aanwezigheid via wifi en het bord van de AI-sessies? | verslag-en-opnames, gedeeld-uit-whatsapp, werknemers-en-locatie | Niet in de eerste versie van v2; later bekijken of het team er iets aan heeft |
| 3 | Vervalt wat aan Notion, Linear en Harvest hangt, nu Dennie die opzegt of heeft afgekoppeld? Moeten de archieven leesbaar blijven? | geheimen-en-koppelingen, service, mail-naar-werk, notities, regels-en-ketens, notion-archief, harvest-en-overstap | De koppelingen en imports vervallen; de gegevens verhuizen mee en blijven leesbaar |
| 4 | Gaat Command op in het algemene portaal, zonder eigen app? | command, werk-scherm | Ja; Dennie is daar in v1 zelf al mee begonnen |
| 5 | Ketens en stappen kwamen uit Notion; DZT Regels doet voorstellen en meldingen. Gaan ze mee en als wat? | regels-en-ketens | Regels mee als vaste regels in het portaal; ketens alleen als ze nog gebruikt worden |
| 6 | Gaat punten en seizoen mee? | profiel-en-team | Later; geen kern |
| 7 | Offboarding is voor één overdracht gemaakt. Gaat het mee? | hr-en-offboarding | Niet; HR wel |
| 8 | De publicatieroute voor Codex: werkt Codex in v2 nog mee? | samenwerking | Hangt af van hoe jij en Jona met AI werken |
| 9 | De vijf onderdelen van kantoor-hulp verdelen over Sales, het ontwikkelportaal en Home? | kantoor-hulp | Ja |
| 10 | Zijn facturen en mail kernmodules? | facturen, mail-kern | Facturen ja, als het team er vanaf 1 januari 2027 mee factureert; mail nee, behalve het inlezen van de supportmail voor de tickets |

## Wat dit voorstel niet zegt

- **Binnen een module** kan een deel wel en een deel niet meegaan. Dat wordt per feature bepaald in stap 6.
- **Wat in v1 achter een flag staat:** of het in productie aan staat is niet bekend. Het voorstel gaat ervan uit dat het meegaat.
- **De cijfers** zijn van het meetpunt van 20 december 2026; wat Dennie daarna bouwde zit er niet in.

## Logboek

- **21 december 2026** (Losseny vroeg; Claude schreef): eerste versie voor alle 55 modules, met tien twijfelgevallen.
