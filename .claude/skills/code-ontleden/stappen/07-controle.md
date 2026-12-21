# Stap 7: de mechanische controle

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [06-schrijven.md](06-schrijven.md). Volgende: [08-index.md](08-index.md).

**Wat je doet:** met een script nagaan wat te tellen en te zoeken is. **Wat je bereikt:** je weet wat ontbreekt en welke
vindplaatsen niet bestaan en je kunt eerlijk zeggen wat de controle niet zegt.

## Het script

```bash
python3 -I <map van het project>/scripts/controle.py <pad van de kopie>
```

Het schrijft `controle/controle.md` met de uitkomst en een bestand per soort bevinding:

| Controle | Wat | Bij het portaal na afloop |
|---|---|---|
| opbouw | elke module heeft een hoofdbestand en functionaliteiten; bestanden langer dan 200 regels | 0 ontbreekt, 7 lang |
| vindplaatsen | elke `bestand:regel` wijst naar een bestaand bestand en een regel die bestaat | 68.425 goed, 0 niet gevonden |
| routes | elke route uit de code staat in minstens één module | 749 van 749 |
| tabellen | elke tabel staat in minstens één module | 349 van 349 |
| achtergrondtaken | elke taak staat in minstens één module | 86 van 86 |
| taal | komma voor "en", emoji's, e-mailadressen | 9 bevindingen |

Pas de patronen voor routes, tabellen en taken aan op die van `inventaris.py`. Zet in `project.json` onder `taken_overslaan` de
bestanden die alleen taken van een eigen zelftoets bevatten.

## Wat de controle niet zegt

**Een vindplaats die bestaat is geen bewijs dat de bewering klopt.** Bij het portaal zijn later drie beschrijvingen opnieuw gelezen:
één had verwisselde regelnummers en noemde functies als gebruikt die niet worden aangeroepen. De controle zag dat niet. Zeg dit er
altijd bij en vraag Losseny of een tweede lezer de modules moet nalopen.

**De tweede lezer** (zo gedaan bij het portaal op 21 december 2026): trek met `scripts/steekproef.py` per domein 13 beweringen met
een vaste startwaarde en laat ze nalopen door lezers (agents met Opus, twee domeinen per lezer, twee tegelijk). Elke lezer opent elke
vindplaats in de kopie op het meetpunt en geeft `klopt`, `klopt deels` of `klopt niet`. Bij het portaal: 141 van 156 klopten, 15
deels, 0 niet. Zet de uitkomst in `controle/tweede-lezer/tweede-lezer.md`. Pas `UITSLUITEN` in het script aan op beschrijvingen die
nog veranderen.

## Herstellen

- **Vindplaatsen die niet bestaan:** kijk eerst naar de soort. Bij het portaal waren alle 110 een schrijfwijze: een migratie zonder
  map ervoor (de naam kwam twee keer voor door een map met terugdraaiscripts) of een verwijzing naar de eigen documentatie. Herstel
  met een script dat eerst nagaat dat het bestand en de regel bestaan; verander nooit een bewering.
- **Een route of tabel zonder module:** zoek de module waar hij hoort en laat hem beschrijven.
- **Taal:** tekens die uit de uitvoer van de code zijn geciteerd (een vinkje) tellen als bevinding; meld ze.

## Klaar als

De uitkomst in `controle/` staat, het hoofdbestand de aantallen noemt en erbij staat wat niet is nagelopen.
