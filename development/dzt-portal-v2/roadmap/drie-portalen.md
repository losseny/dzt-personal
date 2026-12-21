# Roadmap: het portaal in drie delen

> **Status:** idee van Losseny met een advies van Claude; niet besloten
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md). Raakt stap 3 (afbakening) en stap 5 (techniek en opbouw).

**Waarom dit bestand bestaat:** Losseny, 21 december 2026: *"Wat als we portaal verdelen in drie?? Dus de algemene portaal, mt dzt en
een soort development portaal?? Wat vind je daarvan??"*

## Het idee

| Deel | Voor wie | Wat erin komt |
|---|---|---|
| Het algemene portaal | het team | wat het team dagelijks gebruikt |
| Mijn DZT | de klant | wat de klant ziet |
| Een ontwikkelportaal | Losseny en Jona | milestones, features en tasks; iets dat op GitHub Projects lijkt ([uitgangspunten.md](uitgangspunten.md), besluit 11) |

## Wat v1 hiervan al heeft (uit de ontleding)

- **Mijn DZT** is in v1 al een eigen adres (`mijn.`) met een eigen login en de rol klant (module klantportaal).
- **Voor ontwikkeling** staan er losse onderdelen: het Dev-bord in Werk (module service), de release notes en de publicatieroute voor
  Codex (module samenwerking), de feedbackronde (module kantoor-hulp) en het bord van de AI-werknemers (module werknemers-en-locatie).
- **Voor het team** zijn er in v1 meer voorkanten naast elkaar: het portaal, Command, Werk, de Uren-app, Sales, Learning, Mail en het
  kantoorscherm (`docs/ARCHITECTURE.md` van de repo, sectie 3).

## Advies van Claude (voorstel, 21 december 2026)

**Een goed idee, mits het drie voorkanten zijn op één kern en niet drie systemen.**

1. **Mijn DZT apart is het sterkst.** Klanten mogen nooit bij gegevens van het team. Met on-prem komt er een reden bij: Dennie wil alles
   achter VPN met 2FA, maar Mijn DZT en de offertelinks voor klanten moeten van buiten bereikbaar blijven
   ([uitgangspunten.md](uitgangspunten.md), "On-prem"). Een eigen voorkant maakt die grens scherp.
2. **Eén achterkant, één database en één rechtenmodel.** De twee grootste thema's in de knelpunten van v1 zijn "dezelfde regel, lijst of
   telling op meer plekken" (80) en "twee of meer wegen, schermen of systemen voor hetzelfde" (60)
   ([knelpunten-v1/themas.md](knelpunten-v1/themas.md)). Drie losse systemen met elk hun eigen klanten, rechten en taken maken dat erger;
   drie schermen op één kern lossen het op.
3. **Het ontwikkelportaal bundelt wat nu verspreid staat** (Dev-bord, release notes, feedback, AI-werknemers).
4. **Het eigen GitHub Projects is nieuw werk, geen v1.** Het bedient Losseny en Jona, niet het team of de klant. Voorstel: laat in de
   roadmap; tot dan GitHub Projects (besluit 11).
5. **De koppeling voor agents en Neryx** ([assistent.md](assistent.md)) hoort bij de kern, niet bij één van de drie voorkanten.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wordt het portaal in drie delen verdeeld? | Losseny | |
| 2 | Drie voorkanten op één kern, of drie losse systemen? | Losseny | |
| 3 | Waar horen Command en de schermen die alleen van de eigenaar zijn (Kantoor, Strategie, HR, privé): in het algemene portaal of in een vierde deel? | Losseny | |
| 4 | Wanneer komt het eigen onderdeel voor milestones, features en tasks: vroeg of laat in de roadmap? | Losseny | |

## Logboek

- **21 december 2026** (Losseny vroeg om een mening; Claude schreef): eerste versie.
