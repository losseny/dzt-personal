# Roadmap: het portaal in drie delen

> **Status:** besloten (Losseny, 21 december 2026): drie portalen voor de gebruiker op één systeem; het eigen onderdeel voor milestones, features en tasks komt later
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

## Besluiten

| Datum | Besluit | Wie |
|---|---|---|
| 21 december 2026 | Het portaal wordt in drie delen verdeeld (algemeen, Mijn DZT, ontwikkeling): drie portalen voor de gebruiker, elk met een eigen adres, eigen schermen en een eigen menu, op één achterkant en één database | Losseny (*"akkoord"* op het advies van Claude) |
| 21 december 2026 | Het eigen onderdeel voor milestones, features en tasks komt laat in de roadmap; tot dan GitHub Projects | Losseny (*"later"*) |
| 21 december 2026 | De schermen die alleen van de eigenaar zijn komen in het algemene portaal, afgeschermd met inloggen en rechten | Losseny (*"ik denk bij algemene portaal met authentcation en authorization kom je erbij??"*; Claude was het eens) |

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wordt het portaal in drie delen verdeeld? | Losseny | *"dat is beter toch?"* (21 december 2026). Claude: ja, vooral omdat Mijn DZT een andere grens heeft. Besloten: *"akkoord"* (21 december 2026) |
| 2 | Drie voorkanten op één kern, of drie losse systemen? | Losseny | *"Dit weet ik niet zeker. Maar ik wil ook niet alles in een portaal stoppen. Dus wat denk jij?"* (21 december 2026). Advies Claude: drie portalen voor de gebruiker (eigen adres, eigen schermen, eigen menu) op één achterkant en één database, zodat een klant, project of ticket maar één keer bestaat. Besloten: *"akkoord"* (21 december 2026) |
| 3 | Waar horen Command en de schermen die alleen van de eigenaar zijn (Kantoor, Strategie, HR, privé): in het algemene portaal of in een vierde deel? | Losseny | In het algemene portaal, afgeschermd met inloggen en rechten: *"ik denk bij algemene portaal met authentcation en authorization kom je erbij??"* (21 december 2026). Claude is het eens en voegt toe: in v1 is de eigenaar een e-mailadres in de code (22 knelpunten in het thema "de eigenaar en één persoon als uitgangspunt"); in v2 wordt het een rol |
| 4 | Wanneer komt het eigen onderdeel voor milestones, features en tasks: vroeg (als eerste, om v2 zelf mee te plannen) of laat (nadat v2 kan wat v1 kan; tot dan GitHub Projects)? | Losseny | Losseny vroeg wat de vraag betekent; Claude legde hem uit en raadt laat aan. Besloten: *"later"* (21 december 2026) |

## Logboek

- **21 december 2026** (Losseny vroeg om een mening; Claude schreef): eerste versie.
- **21 december 2026** (Losseny antwoordde; Claude schreef): de antwoorden op de vier vragen.
- **21 december 2026** (besluiten Losseny: *"akkoord"* en *"later"*; Claude schreef): de drie besluiten.
