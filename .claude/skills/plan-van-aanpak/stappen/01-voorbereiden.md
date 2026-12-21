# Stap 1: voorbereiden en de werkwijze afspreken

Stap van de skill [plan-van-aanpak](../SKILL.md). Volgende: [02-doel-en-eisen.md](02-doel-en-eisen.md).

**Wat je doet:** kijken wat er ligt en de werkwijze voorleggen. **Wat je bereikt:** het plan begint op de stand van nu en Losseny weet
hoe het gemaakt wordt.

## Wat er eerst moet zijn

- **De ontleding van de oude versie,** gemaakt met de skill `code-ontleden`: de modules, de index van alle functionaliteiten en per
  module `knelpunten.md`. Zonder ontleding is er niets af te bakenen en zijn features niet aan de oude versie te hangen. Is de
  ontleding er niet, zeg dat en doe die eerst.
- **De map voor de roadmap:** `development/<project>-v2/roadmap/` met een hoofdbestand `roadmap.md`.

## Eerst kijken wat er nieuw is

Losseny, 21 december 2026: *"check eerst wat er nieuw is bijgekomen"*. Doe dat altijd voor je begint:

```bash
git -C <dzt-personal> log --oneline <laatste bekende commit>..HEAD     # wat is er vastgelegd sinds de vorige keer
git -C <dzt-personal> diff --stat <laatste bekende commit> HEAD
```

- Lees wat een andere sessie in de roadmap heeft gezet (doel, eisen, wensen).
- Lees de nieuwe mail die het project raakt, vooral van Dennie. Bij het portaal stond in een mail van 19 december 2026 dat hij alles
  on-prem wil, terwijl een eis zei dat v2 naar de cloud kan. Meld zo'n tegenspraak direct (`CLAUDE.md` §7).
- Kijk of de oude versie na het meetpunt is veranderd.

## De werkwijze voorleggen

Leg de stappen van de skill voor als tabel (stap, onderdeel, wat we beslissen, wat het oplevert) en vraag of de volgorde goed is.
Schrijf nog niets. Bij het portaal keurde Losseny de volgorde goed en liet hij later één stap vervallen (de ontwerpregels per thema:
*"dat kan bij het plannen en oppaken van het werk zelf"*).

## Hoe elke stap verloopt

1. Claude legt een voorstel voor, met de keuzes naast elkaar en een advies.
2. Losseny besluit. Zijn woorden komen letterlijk in het bestand van de stap, met de datum.
3. Bij een grote stap (afbakening, opbouw, milestones) werkt Claude het zelf uit, vraagt alleen bij twijfel en daarna nemen ze het
   door. Losseny, 21 december 2026: *"ik denk dat jij dit zelf kan doen toch?? En bij lastige gevallen of twijfelachtige gevallen
   vragen aan mij?? En als je klaar ben doornemen??"*
4. Een voorstel van Claude is geen besluit. Zet de status van een bestand pas op "besloten" na zijn woord.

## Drie dingen waar Claude zich aan houdt

- **Geen data of doorlooptijden van Claude.** Een milestone krijgt een "klaar als"; een planning in de tijd komt van Losseny.
- **Bij elk onderdeel de herkomst:** waarom, het belang, de bron en wie het zei of besloot.
- **Eén onderwerp per bestand,** met `roadmap.md` als lijst van wat er staat en als plek voor het plan met de stand per stap.

## Klaar als

Losseny de volgorde van de stappen heeft goedgekeurd en het plan met de stand per stap in `roadmap.md` staat.
