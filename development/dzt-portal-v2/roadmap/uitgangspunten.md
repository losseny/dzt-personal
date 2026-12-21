# Roadmap: de uitgangspunten

> **Status:** besloten op elf punten (Losseny, 21 december 2026); één vraag open
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md). Dit is stap 1 van het plan van aanpak.

**Waarom dit bestand bestaat:** het plan van aanpak moet op vaste grond staan: wie beslist, waar v2 draait, hoe we het plan maken en
wat er wanneer moet liggen. Losseny gaf op 21 december 2026 antwoord op vier vragen van Claude en voegde een vijfde punt toe.

## Besluiten

| # | Besluit | Wat Losseny zei (21 december 2026) |
|---|---|---|
| 1 | Dennie weet van v2. Alles wat met de code te maken heeft, bepaalt Losseny. | *"hij weet ervan en alles code gerelateerd bepaal ik."* |
| 2 | V2 draait voorlopig on-prem, omdat dat het doel van Dennie is. Het echte besluit volgt na het onderzoek van Losseny. | *"oke zijn doel is on prem. Dan doen we dat voorlopig en maken we echt een besluit na mijn onderzoek."* |
| 3 | Het plan van aanpak wordt in zeven stappen gemaakt (zie [roadmap.md](roadmap.md), Plan). | *"ja is goed"* |
| 4 | Als Dennie terug is, liggen er: het plan van aanpak voor het portaal en voor Neryx en de code templates van beide. De manier waarop we het plan van aanpak maken wordt een skill, zodat hetzelfde voor Neryx kan. | *"de plan van aanpak voor portaal en neryx en de code templates van beide. Dus de manier hoe we de pva/roadmap maken wordt een skill zodat we hetzelfde kunne doen voor neryx"* |
| 5 | Het plan werkt met milestones, features en tasks. | *"Ook wil ik werken met milstones features en tasks."* |
| 6 | Aan het portaal werken Jona en Losseny, met AI. Aan Neryx werkt voorlopig Losseny, met AI waar AI gebruikt mag worden. | *"jona en ik aan het portaal met ai en neryx voorlopig ik met ai, waar ai gebruik mag"* |
| 7 | Een code template is een leeg project waar we vanuit beginnen. De projecten in `~/Projects/inspirations` dienen als basis voor een template voor C# en Angular; er is ook een template voor NestJS, voor het geval het toch NestJS wordt. | *"ja gewoon een template waar we vanuit beginnen. We kunnen de projecten uit inspirations gebruiken om een template te maken voor bijvoorbeel c#, angular. ook heb een nestjs template die we kunnen gebruiken als we toch voor nestjs kiezen"* |
| 8 | Het onderzoek waarna het echte besluit over on-prem valt, is het voorstel met kosten dat Dennie voor 5 januari 2027 vraagt. | *"ja de voortstel"* |
| 9 | Een milestone krijgt een zin die zegt wanneer hij af is. | *"vaar a ja"* |
| 10 | Een feature noemt de functionaliteiten van v1 die hij vervangt, als code met titel: `URN-02 - Een uur schrijven`. | *"vraag b wil code plus een titel dus: URN-02 - Titel van de feature. IS beter toch?? en lost op wat je benoemde toch??"* |
| 11 | De tasks: voor nu de documenten volgens de opbouw van Logidon samen met GitHub Projects. Later komt er in het portaal iets dat op GitHub Projects lijkt; vanaf dan wordt dat gebruikt. | *"Voor nu docs aan de hand van de logidon docs template en github projects. En dan een soort gelijk github projects in het portaal bouwen en het voortaan daar gebruiken."* |

## On-prem: waar het vandaan komt

Dennie schreef op 19 december 2026 aan Losseny en Jona: *"Ik wil niet afhankelijk zijn van de cloud. Uiteindelijk wil ik alles on-prem,
met goede beveiliging, zodat we er altijd bij kunnen."* Hij wil het portaal, de database en de eigen tools op eigen hardware op
kantoor, alleen bereikbaar via VPN met 2FA en dus niet meer via Cloudflare. Mijn DZT, de offertelinks voor klanten en de koppelingen
die van buiten binnenkomen moeten bereikbaar blijven. Hij vraagt een voorstel met kosten om op 5 januari 2027 te bespreken. De mail:
[alles on-prem, alleen bereikbaar via VPN met 2FA](../../../intern/beveiliging/mail/2026-12-19-alles-on-prem-via-vpn-met-2fa-dennie.md).

Dit botste met wat Losseny eerder op 21 december 2026 zei (*"waarschijnlijk naar de cloud op een bepaald punt"*, [doel.md](doel.md) §1) en
met eis 3. Met besluit 2 geldt voorlopig on-prem; eis 3 is daarop aangepast ([eisen.md](eisen.md)).

Wat dit voor v2 betekent (gevonden door Claude, uit de mail en de ontleding): v1 is van buiten bereikbaar via Cloudflare en gebruikt
Cloudflare Access voor het inloggen van medewerkers (module identiteit). Als dat vervalt, moet v2 het inloggen zelf regelen. Hoe, hoort
bij stap 5 (techniek en opbouw).

## Milestones, features en tasks

De indeling zelf volgt in stap 6. Wat de niveaus betekenen:

| Niveau | Wat het is | Van wie de omschrijving is |
|---|---|---|
| Milestone | Een bak met gerelateerde features | Losseny, 21 december 2026: *"milestone is een bak met gerelateerde features"* |
| Feature | Staat onder een milestone. Een stuk dat een gebruiker of beheerder kan gebruiken | Losseny, 21 december 2026: *"features zijn onder milestones"*; de tweede zin is een voorstel van Claude |
| Task | Een concreet stuk werk onder één feature | Voorstel van Claude, 21 december 2026 |

Voorstel van Claude (21 december 2026), niet besloten: een feature verwijst naar de functionaliteiten van v1 die hij vervangt (de codes
uit de ontleding) en naar de knelpunten die hij raakt, zodat aan het eind te controleren is dat geen functionaliteit is vergeten.

~~Claude omschreef een milestone eerst als "een toestand die af is, met een klaar als".~~ Vervangen op 21 december 2026 door de
omschrijving van Losseny. Of een milestone daarnaast een "klaar als" krijgt, is niet besloten.

Dit is een aanpassing van stap 6 (de fasering krijgt deze vorm) en een toevoeging aan de mappen van de roadmap. De stappen 1 tot en met
5 veranderen er niet door.

## Volgorde van het werk voor Dennie terug is

Voorstel van Claude (21 december 2026), omdat het een op het ander bouwt:

1. Het plan van aanpak voor het portaal, stap voor stap.
2. De werkwijze vastleggen als skill.
3. Neryx ontleden met de skill `code-ontleden`; zonder ontleding is er voor Neryx geen afbakening te maken.
4. Het plan van aanpak voor Neryx met de nieuwe skill.
5. De code templates van beide.

Dennie is vrij tot en met maandag 4 januari 2027 en terug op dinsdag 5 januari; de strategiesessie is op 8 januari 2027
([overdracht](../../../intern/overleg/mail/2026-12-19-overdracht-21-december-tot-4-januari-dennie.md)).

## Waar de tasks staan

**Besloten op 21 december 2026 (besluit 11):** voor nu de documenten volgens de opbouw van Logidon samen met GitHub Projects; later een
eigen onderdeel in het portaal. Daarvoor noemde Losseny de mogelijkheden: *"in de docs folder met een project template die ik heb gestuurd
over logidon, of github projects of jira, of in het portaal zelf. Of combos van verscillende. zoals de docs en portaal."*

De opbouw van Logidon staat in
[de bron van 12 december 2026](../../../intern/klantdocumentatie/bronnen/2026-12-12-logidon-odoo-documentatie-structuur.md): genummerde
hoofdmappen, een index per map, sjablonen en bovenaan elk document een statusblok (status, geldt voor, gecontroleerd tegen welke commit,
code, bronnen).

Advies van Claude van voor het besluit (voorstel, 21 december 2026; niet overgenomen voor de tasks): **de documenten samen met het portaal.**

| Wat | Waar | Waarom |
|---|---|---|
| Milestones en features | In de documenten, met een statusblok zoals bij Logidon | Ze veranderen weinig, hebben herkomst nodig en verwijzen naar de ontleding van v1 |
| Tasks | Als projecttaken in het portaal | Daar werkt het team al, er kunnen uren op een taak worden geschreven en Dennie zegt de andere diensten juist op (Linear en Notion; hij vraagt ook naar Trello) |

- **GitHub Projects** is het alternatief als de tasks dicht bij de code en de wijzigingen moeten staan.
- **Jira** raadt Claude af: het is een nieuw abonnement terwijl Dennie abonnementen opzegt
  ([mail van 19 december 2026](../../../intern/tools/mail/2026-12-19-notion-en-abonnementen-opzeggen-dennie.md)).
- Eén feit op één plek: een task staat niet ook in een document. Een feature in de documenten verwijst naar zijn project of zijn taken
  in het portaal.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wie bouwt en onderhoudt v2: jij zelf, met het team, met AI-agents? | Losseny | Jona en Losseny aan het portaal, met AI; aan Neryx voorlopig Losseny, met AI waar het mag (besluit 6) |
| 2 | Wat bedoel je met de code templates? | Losseny | Een leeg project waar we vanuit beginnen (besluit 7) |
| 3 | Waar staan de tasks: in de documenten van de roadmap, als projecttaken in het portaal, of ergens anders? | Losseny | Voor nu de documenten volgens Logidon samen met GitHub Projects; later in het portaal (besluit 11) |
| 4 | Welk onderzoek bedoel je bij besluit 2? | Losseny | Het voorstel dat Dennie voor 5 januari 2027 vraagt (besluit 8) |
| 5 | Krijgt een milestone een zin die zegt wanneer hij af is, en noemt een feature welke functionaliteiten van v1 hij vervangt? | Losseny | Ja op beide; de functionaliteiten als code met titel (besluiten 9 en 10). Claude leest "Titel van de feature" als de titel van de functionaliteit uit v1 `[niet bevestigd]` |
| 6 | Waar mag AI bij Neryx niet gebruikt worden? | Losseny | Vanwege de WBSO: *"wegens wbso bedoel ik. Kan ik niet overal ai gebruiken bij neryx"* (21 december 2026). Welke onderdelen: uit te zoeken bij het plan van aanpak voor Neryx |
| 7 | Waar staat de template voor NestJS? In `~/Projects/inspirations` staan alleen de twee .NET-projecten en het Angular-project. | Losseny | Die voegt Losseny later toe (21 december 2026) |
| 8 | Kent Jona C# en Angular? | Losseny | *"hij is nog een junior"* (21 december 2026). Weegt mee bij stap 5 |
| 9 | Het portaal in drie delen: zie [drie-portalen.md](drie-portalen.md) | Losseny | Besloten op 21 december 2026: drie portalen op één systeem ([drie-portalen.md](drie-portalen.md), Besluiten) |

## Logboek

- **21 december 2026** (Losseny antwoordde op vier vragen en noemde milestones, features en tasks; Claude schreef): eerste versie.
- **21 december 2026** (Losseny: *"features zijn onder milestones"* en *"milestone is een bak met gerelateerde features"*; Claude schreef): de omschrijving van milestone en feature aangepast.
- **21 december 2026** (Losseny antwoordde op de vijf open vragen; Claude schreef): de besluiten 6, 7 en 8, de mogelijkheden voor de plek van de tasks met een advies en twee nieuwe vragen.
- **21 december 2026** (Losseny antwoordde; Claude schreef): de besluiten 9, 10 en 11, de WBSO als reden voor de grens aan AI bij Neryx, en het idee van drie portalen in een eigen bestand.
