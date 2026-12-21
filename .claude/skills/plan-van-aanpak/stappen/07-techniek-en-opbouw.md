# Stap 7: de techniek en de opbouw

Stap van de skill [plan-van-aanpak](../SKILL.md). Vorige: [06-afbakening.md](06-afbakening.md). Volgende: [08-milestones-en-features.md](08-milestones-en-features.md).

**Wat je doet:** de techniek kiezen en de opbouw vastleggen. **Wat je bereikt:** de basis voor de code templates.

## De techniek

1. **Kijk wat de oude versie is** (uit de ontleding) en **wat Losseny al gebouwd heeft** in de techniek waar hij aan denkt. Bij het
   portaal: de projecten in `~/Projects/inspirations`. Lees de code, niet alleen de mappen.
2. **Leg de keuzes naast elkaar** met wat ervoor en ertegen pleit bij dit project, met de feiten uit de ontleding erbij.
3. **Zeg wat het advies kan omgooien** en vraag ernaar. Bij het portaal raadde Claude eerst C# aan omdat Losseny erin werkt; toen hij
   zei NestJS even goed of beter te kennen, werd het NestJS. Vraag dus eerst hoe goed hij elke keuze kent.
4. **Zeg wat je niet hebt nagezocht:** versies, kosten, de stand van een dienst. Een advies uit algemene kennis heet zo.

Het besluit komt in `techniekkeuze.md`; de overweging over de afgevallen keuze blijft staan als herkomst.

## De opbouw: een map met een bestand per onderwerp

| Bestand | Inhoud |
|---|---|
| `opbouw.md` | Het voorstel in het kort en alle vragen op een rij |
| `wat-losseny-al-bouwde.md` | Wat er in zijn voorbeelden staat en wat in dit project anders moet |
| `achterkant.md` | Lagen, een deel per module, de grens tussen modules, achtergrondtaken, het spoor van wijzigingen |
| `voorkant.md` | De toepassingen, de gedeelde bouwstenen, de pagina's per module |
| `database.md` | De database, schema's, migraties, eenheden, het verhuizen van gegevens |
| `regels-voor-de-template.md` | De paar regels uit de knelpunten die de template moet afdwingen |
| `koppeling-...md` | Koppelingen met andere systemen (bij het portaal: agents en Neryx) |

Elk bestand eindigt met de twijfelgevallen: de vraag en wat Claude zou doen.

## De regels voor de template

Niet per thema een regel: dat hoort bij het oppakken van het werk. Wel de regels die de opbouw zelf bepalen, elk met het thema en het
aantal knelpunten waar hij uit volgt en hoe de template hem afdwingt. Bij het portaal tien, zoals: een regel staat op één plek; wie
wat mag hangt aan een rol; een module gebruikt een andere alleen via haar services; elke wijziging laat een spoor na.

## Waarnemingen bij de voorbeelden van Losseny

Schrijf op wat in het project anders moet dan in zijn voorbeelden, met de vindplaats en de reden. Zeg erbij dat het geen oordeel is:
het zijn kleine projecten en het doel is dat de template het goed zet.

## Wat open mag blijven

Wat op een ander besluit wacht (bij het portaal: de inlogdienst en on-prem) krijgt een eigen bestand met de overweging; de template
houdt het open.

## Klaar als

De techniek is besloten en de vragen over de opbouw zijn beantwoord of staan als "wacht op" in de open punten.
