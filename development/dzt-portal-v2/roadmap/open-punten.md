# Roadmap: alle open punten

> **Status:** overzicht (Claude, 21 december 2026)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md). Dit is stap 7 van het plan van aanpak, samen met [risicos.md](risicos.md).

**Waarom dit bestand bestaat:** de open vragen staan verspreid over de bestanden van de roadmap. Dit is de lijst op één plek, met een
verwijzing naar het bestand waar de vraag thuishoort. Het antwoord komt in dat bestand, niet hier.

## Te bespreken met Dennie

| # | Punt | Bestand |
|---|---|---|
| 1 | Het voorstel over on-prem met kosten, gevraagd voor 5 januari 2027; daarna het echte besluit over waar v2 draait | [uitgangspunten.md](uitgangspunten.md), besluiten 2 en 8 |
| 2 | De regel in de `CLAUDE.md` van v1 om wijzigingen bij te houden: is de tekst goed en komt hij erin? | [overgang-regel-voor-v1.md](overgang-regel-voor-v1.md) |
| 3 | Bevriest een module in v1 zodra v2 hem overneemt? | [overgang.md](overgang.md), open vraag 2 |
| 4 | De open vragen per module over de bedoeling van v1 | `open-vragen.md` in elke module van [../v1/modules/modules.md](../v1/modules/modules.md) |
| 17 | Hoe wordt losse support zonder contract nu gefactureerd en tegen welk tarief? | [opbouw/entiteiten/uren-zonder-project.md](opbouw/entiteiten/uren-zonder-project.md) |

## Te beslissen door Losseny

| # | Punt | Bestand |
|---|---|---|
| 5 | De inlogdienst: een clouddienst of zelf hosten; inloggen met het Google-account; de keuzes voor de klant in Mijn DZT | [inloggen.md](inloggen.md) |
| 6 | Werkt Codex in v2 nog mee? | [afbakening/afbakening.md](afbakening/afbakening.md), herziening punt 1 |
| 7 | De ketens: Claude stelde voor ze mee te nemen; Losseny kan nog anders beslissen | [afbakening/afbakening.md](afbakening/afbakening.md), herziening punt 2 |
| 8 | Wat een agent zelf mag doen en waarvoor eerst een Ja nodig is; drie losse agents of één met drie rollen | [assistent.md](assistent.md), open vragen 3 en 5 |
| 9 | Wat de chat op het niveau van Discord precies inhoudt | [chat.md](chat.md) |
| 10 | Geldt de techniek van het portaal ook voor Neryx, of blijft Neryx in zijn eigen techniek? | [techniekkeuze.md](techniekkeuze.md), open vraag 4 |
| 11 | Welke delen van Neryx moeten zonder AI, vanwege de WBSO? | [uitgangspunten.md](uitgangspunten.md), open vraag 6 |
| 12 | De 82 twijfelgevallen van de schrijvers van de features | [milestones/twijfelgevallen/twijfelgevallen.md](milestones/twijfelgevallen/twijfelgevallen.md) |
| 13 | De open vragen in de features zelf (88 van de 353 features hebben er een of meer) | de sectie "Open vragen" in elk featurebestand onder [milestones/](milestones/milestones.md) |

## Wacht op iets

| # | Punt | Wacht op | Bestand |
|---|---|---|---|
| 14 | De opbouw van de achterkant omwerken naar NestJS; de richting van de lagen en de bibliotheek voor de database | De NestJS-template van Losseny in `~/Projects/inspirations` | [opbouw/achterkant.md](opbouw/achterkant.md) |
| 15 | Hoe meldingen van Neryx in v2 binnenkomen | Het ontleden van Neryx | [doel.md](doel.md), open vraag 1; [opbouw/koppeling-agents-en-neryx.md](opbouw/koppeling-agents-en-neryx.md) |
| 16 | De code templates van het portaal | Punt 14 | [uitgangspunten.md](uitgangspunten.md), besluiten 4 en 7. **21 december 2026:** eerste versie van de template voor de achterkant gemaakt, niet goedgekeurd: [opbouw/template-nestjs.md](opbouw/template-nestjs.md) |
| 17 | Het plan van aanpak en de template voor Neryx | Het ontleden van Neryx; de skill `plan-van-aanpak` is er sinds 21 december 2026 | [uitgangspunten.md](uitgangspunten.md), "Volgorde van het werk" |
| 18 | De tasks per feature in GitHub Projects | Het begin van het werk aan een feature | [uitgangspunten.md](uitgangspunten.md), besluit 11 |

## Niet nagezocht

- Welke versies van NestJS en Angular lange ondersteuning hebben.
- Wat inlogdiensten kosten en kunnen.
- Hoe de huisstijl `dzt-style` is opgebouwd.
- Wat er in v1 is veranderd sinds het meetpunt van 20 december 2026.

## Logboek

- **21 december 2026** (Claude schreef): eerste versie, verzameld uit de bestanden van de roadmap.
- **21 december 2026** (Claude schreef): punt 16 aangevuld met de eerste versie van de NestJS-template.
