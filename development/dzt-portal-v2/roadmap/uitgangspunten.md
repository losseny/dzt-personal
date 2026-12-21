# Roadmap: de uitgangspunten

> **Status:** besloten op vijf punten (Losseny, 21 december 2026); vijf vragen open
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

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wie bouwt en onderhoudt v2: jij zelf, met het team, met AI-agents? | Losseny | |
| 2 | Wat bedoel je met de code templates: een leeg project in de gekozen techniek met de mappen en lagen erin, of iets anders? | Losseny | |
| 3 | Waar staan de tasks: in de documenten van de roadmap, als projecttaken in het portaal, of ergens anders? | Losseny | |
| 4 | Welk onderzoek bedoel je bij besluit 2: het voorstel met kosten dat Dennie voor 5 januari 2027 vraagt? | Losseny | |
| 5 | Krijgt een milestone een "klaar als", en verwijst een feature naar de functionaliteiten en knelpunten van v1? | Losseny | |

## Logboek

- **21 december 2026** (Losseny antwoordde op vier vragen en noemde milestones, features en tasks; Claude schreef): eerste versie.
- **21 december 2026** (Losseny: *"features zijn onder milestones"* en *"milestone is een bak met gerelateerde features"*; Claude schreef): de omschrijving van milestone en feature aangepast.
