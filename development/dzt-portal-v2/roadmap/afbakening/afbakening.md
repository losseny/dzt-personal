# Roadmap: de afbakening per module

> **Status:** besloten (Losseny, 21 december 2026), daarna herzien: wat voor één persoon is gebouwd gaat ook mee; één vraag open (Codex)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [../roadmap.md](../roadmap.md). Dit is stap 3 van het plan van aanpak.

**Waarom dit bestand bestaat:** eis 1 zegt dat v2 alles kan wat v1 kan. Per module moet vaststaan of hij meegaat, in welk portaal hij
komt en of hij een kernmodule is. Losseny, 21 december 2026: *"deze manier is goed, maar ik denk dat jij dit zelf kan doen toch?? En
bij lastige gevallen of twijfelachtige gevallen vragen aan mij?? En als je klaar ben doornemen??"*

**Hoe gemaakt:** Claude vulde per module vier velden in op grond van de ontleding van v1, de eisen en de besluiten in de roadmap. Alles
was een voorstel tot Losseny het doornam. Op 21 december 2026 besloot hij: *"offboarding gaat mee en voor de rest is het goed."* Bij
elke vraag geldt dus wat Claude voorstelde, behalve bij offboarding.

## De velden

| Veld | Keuzes |
|---|---|
| Gaat mee? | ja, zoals het is / ja, maar anders / samenvoegen (geen eigen module meer) / deels / niet in de eerste versie / niet |
| Portaal | algemeen / Mijn DZT / ontwikkeling / de kern eronder ([../drie-portalen.md](../drie-portalen.md)) |
| Kernmodule | ja / nee / twijfel. Kernmodules zitten in v2 voordat v1 wordt overgenomen ([../overgang.md](../overgang.md), besluit 4) |

## Uitkomst

Na de besluiten van 21 december 2026, met de herziening.

| Gaat mee? | Modules | Functionaliteiten |
|---|---|---|
| ja, zoals het is | 28 | 835 |
| ja, maar anders | 21 | 983 |
| samenvoegen | 3 | 107 |
| deels | 1 | 21 |
| niet | 2 | 30 |
| **Totaal** | **55** | **1976** |

"Deels" en "niet" tellen hier de hele module; welk deel van een module meegaat, staat in het bestand van het domein.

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

## De kernmodules

Besloten op 21 december 2026: 15 modules, samen 673 functionaliteiten. Dit zijn de modules waar de rest op leunt of die het team elke dag gebruikt; ze zitten in v2 voordat v1 wordt overgenomen.

| Module | Functionaliteiten |
|---|---|
| facturen | 29 |
| klanten | 39 |
| achtergrond-en-ai | 33 |
| datamodel | 45 |
| geheimen-en-koppelingen | 29 |
| identiteit | 40 |
| server | 47 |
| toetsen-en-poorten | 23 |
| uitrol-en-bewaking | 37 |
| home | 71 |
| schil | 50 |
| uren | 46 |
| uren-mcp | 68 |
| projecten | 51 |
| service | 65 |

`facturen` is een kernmodule (Losseny, 21 december 2026: *"facturen is een kern module"*).

## De tien vragen en wat is besloten

Losseny, 21 december 2026: *"offboarding gaat mee en voor de rest is het goed."* De kolom "Besloten" is dus wat Claude voorstelde, behalve bij vraag 7.

| # | Vraag | Modules | Besloten |
|---|---|---|---|
| 1 | Gaan de privé-onderdelen van Dennie mee naar v2: Groei, Fit, Verbouwing en Financiën? Strategie is van het bedrijf. | prive | ~~Strategie mee; de vier privé-onderdelen niet in het bedrijfsportaal.~~ Herzien: alle vijf gaan mee |
| 2 | Gaan de hulpmiddelen mee die voor één persoon zijn gebouwd: de idee-recorder, de stemnotities, de Wispr-lezer, gedeeld uit WhatsApp, de aanwezigheid via wifi en het bord van de AI-sessies? | verslag-en-opnames, gedeeld-uit-whatsapp, werknemers-en-locatie | ~~Niet in de eerste versie van v2.~~ Herzien: gaan mee |
| 3 | Vervalt wat aan Notion, Linear en Harvest hangt, nu Dennie die opzegt of heeft afgekoppeld? Moeten de archieven leesbaar blijven? | geheimen-en-koppelingen, service, mail-naar-werk, notities, regels-en-ketens, notion-archief, harvest-en-overstap | De koppelingen en imports vervallen; de gegevens verhuizen mee en blijven leesbaar |
| 4 | Gaat Command op in het algemene portaal, zonder eigen app? | command, werk-scherm | Ja; Dennie is daar in v1 zelf al mee begonnen |
| 5 | Ketens en stappen kwamen uit Notion; DZT Regels doet voorstellen en meldingen. Gaan ze mee en als wat? | regels-en-ketens | Regels mee als vaste regels in het portaal; ~~ketens alleen als ze nog gebruikt worden~~ herzien: ketens gaan ook mee (voorstel Claude) |
| 6 | Gaat punten en seizoen mee? | profiel-en-team | Later; geen kern |
| 7 | Offboarding is voor één overdracht gemaakt. Gaat het mee? | hr-en-offboarding | HR en offboarding gaan allebei mee (Losseny: *"offboarding gaat mee"*); Claude stelde voor offboarding niet mee te nemen |
| 8 | De publicatieroute voor Codex: werkt Codex in v2 nog mee? | samenwerking | Nog open: hangt af van hoe Losseny en Jona met AI werken |
| 9 | De vijf onderdelen van kantoor-hulp verdelen over Sales, het ontwikkelportaal en Home? | kantoor-hulp | Ja |
| 10 | Zijn facturen en mail kernmodules? | facturen, mail-kern | Facturen ja (*"facturen is een kern module"*); mail nee, behalve het inlezen van de supportmail voor de tickets |

## Herziening van 21 december 2026

Losseny reageerde op de punten die Claude wilde nagaan:

| # | Punt | Antwoord van Losseny | Gevolg |
|---|---|---|---|
| 1 | Werkt Codex in v2 nog mee? | *"dat weet ik niet zeker. Mag open blijven"* | Blijft open |
| 2 | Worden de ketens nog gebruikt? | *"wat zijn dat??"* | Claude legde uit wat ketens zijn en stelt voor ze mee te nemen (eis 1); Losseny kan nog anders beslissen |
| 3 | Factureert het team vanaf 1 januari 2027 met het portaal? | *"facturen is een kern module"* | `facturen` is een kernmodule, zonder voorwaarde |
| 4 | Weet Dennie dat wat hij voor zichzelf bouwde niet meegaat? | *"Nee deze moeten mee. Waarom zouden ze niet mee moeten gaan??"* | De vragen 1 en 2 hierboven zijn herzien: de privé-onderdelen en de hulpmiddelen voor één persoon gaan mee, afgeschermd met rollen en rechten |

Waarom Claude ze er eerst uit liet: ze zijn voor één persoon gebouwd en privézaken in een bedrijfsportaal vragen een extra afscherming.
Dat weegt niet op tegen eis 1 (v2 kan alles wat v1 kan).

## Wat deze afbakening niet zegt

- **Binnen een module** kan een deel wel en een deel niet meegaan. Dat wordt per feature bepaald in stap 6.
- **Wat in v1 achter een flag staat:** of het in productie aan staat is niet bekend. Het voorstel gaat ervan uit dat het meegaat.
- **De cijfers** zijn van het meetpunt van 20 december 2026; wat Dennie daarna bouwde zit er niet in.

## Logboek

- **21 december 2026** (Losseny vroeg; Claude schreef): eerste versie voor alle 55 modules, met tien twijfelgevallen.
- **21 december 2026** (besluit Losseny: *"offboarding gaat mee en voor de rest is het goed."*; Claude schreef): de afbakening van voorstel naar besluit; de elf modules met twijfel ingevuld.
- **21 december 2026** (Losseny antwoordde op de vier punten; Claude schreef): de herziening: wat voor één persoon is gebouwd gaat mee, facturen is een kernmodule, Codex blijft open.
