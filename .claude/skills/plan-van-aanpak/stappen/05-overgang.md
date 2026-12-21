# Stap 5: de overgang van oud naar nieuw

Stap van de skill [plan-van-aanpak](../SKILL.md). Vorige: [04-uitgangspunten.md](04-uitgangspunten.md). Volgende: [06-afbakening.md](06-afbakening.md).

**Wat je doet:** beslissen hoe de nieuwe versie de oude vervangt en hoe je bijhoudt wat er in de oude verandert. **Wat je bereikt:**
je weet hoe oud en nieuw naast elkaar bestaan.

## Eerst de feiten

- Draait de oude versie in productie en wie werkt erin?
- Wordt er nog aan gebouwd en door wie? Bij het portaal stond de repo een paar uur na het meetpunt al tien commits verder.
- Waar staan de regels: in de code of in de database?

## De drie manieren

| | Hoe | Voordeel | Nadeel |
|---|---|---|---|
| A. In één keer | Helemaal bouwen naast de oude en op één dag overstappen | Oud en nieuw raken elkaar niet | Tot de overstap heeft niemand er iets aan en de oude verandert intussen |
| B. Per module, op de database van de oude | De nieuwe schrijft in dezelfde tabellen | Geen gegevens verhuizen | Twee systemen schrijven in dezelfde tabellen; het datamodel is niet te verbeteren |
| C. Per module, met een eigen datamodel | De gegevens verhuizen per module één keer; de module gaat in de oude uit | Schoon datamodel, per module winst | Wat een module van een andere nodig heeft moet tijdelijk uit de oude gelezen worden |

Bij het portaal koos Losseny C.

## De vragen

1. A, B of C?
2. Hoe houden we bij wat er in de oude versie verandert?
3. Hoe vaak nemen we een nieuw meetpunt?
4. Mag de oude versie worden aangepast om de overgang te helpen?

## Bijhouden wat de oude versie verandert

Twee bronnen naast elkaar (idee van Losseny, uitgewerkt door Claude):

| Bron | Wat hij geeft |
|---|---|
| Git en de indeling van de ontleding | Welke bestanden sinds het meetpunt zijn gewijzigd en bij welke module ze horen. Volledig |
| Een notitie per wijziging, op een regel in de werkregels van de oude versie | Wat er voor de gebruiker veranderde en waarom; de AI die de oude versie bouwt schrijft hem |

- Stel de tekst van de regel op als voorstel in een eigen bestand. **Pas niets aan in de repo van de oude versie:** dat is aan
  Losseny en de eigenaar van die repo.
- Per feature nagaan wat er veranderd is; de hele inventaris opnieuw per milestone.

## Wat bijhouden niet oplost

Zeg het erbij: alles wat in de oude versie bij komt hoort bij "alles wat de oude kan". Of een module bevriest zodra de nieuwe hem
overneemt is een afspraak met wie de oude bouwt.

## Klaar als

`overgang.md` de afgewogen manieren, de besluiten en de open vragen bevat.
