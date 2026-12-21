# Stap 9: de meldingen over de indeling nalopen en verplaatsen

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [08-index.md](08-index.md). Volgende: [10-afronden.md](10-afronden.md).

**Wat je doet:** nagaan wat de schrijvers als verkeerd ingedeeld meldden. **Wat je bereikt:** de indeling klopt met wat de code
laat zien, op besluit van Losseny.

## 1. De meldingen indelen in soorten

Lees elke melding en zet hem in één soort. Bij het portaal (157 meldingen):

| Soort | Wat | Aantal | Oordeel |
|---|---|---|---|
| A | Een script is de beheeropdracht van één module | 44 | Voorstel: de map met scripts per bestand verdelen |
| B | Een heel bestand hoort bij een andere module | 29 | Per bestand nalopen in de code |
| C | Een deel van een gedeeld bestand hoort bij een andere module | 57 | Geen wijziging: het deel is al beschreven waar het hoort |
| D | Een bestand of functie wordt door veel modules gebruikt | 12 | Besluit nodig: laten staan of een module voor gedeelde hulp |
| E | Opmerking zonder verplaatsing | 15 | Geen wijziging |

## 2. Nalopen in de code

```bash
python3 -I <map van het project>/scripts/gebruik.py <pad van de kopie> <bestand> [<bestand> ...]
python3 -I <map van het project>/scripts/gebruik.py <pad van de kopie> --scripts
```

Per bestand: waar het nu staat, welke bestanden het gebruiken en wat het zelf gebruikt, per module. Het script leest de
`import`-regels; pas dat aan op de taal van het project. Het gebruik is een aanwijzing, geen bewijs: veel scripts importeren alleen
een gedeelde hulp. Zeg erbij wat je zelf niet hebt gelezen.

Oordeel per bestand: **overnemen** (de code ondersteunt de melding duidelijk), **besluit nodig** (code en schrijvers wijzen niet
dezelfde kant op) of **niet overnemen** (met de reden).

## 3. Voorleggen

Schrijf de uitkomst in `controle/indeling-nagelopen/`, een bestand per soort, met de meldingen letterlijk en het gebruik per bestand
als bewijs. Leg de vragen voor. Een voorstel van Claude is geen besluit: verander niets voor Losseny heeft besloten.

## 4. Doorvoeren

Na het besluit:

1. Pas `DOMEINEN` in `indeling.py` aan en draai het script: 0 fouten.
2. Bepaal welke bestanden zijn verplaatst door de oude en de nieuwe toewijzing te vergelijken (`indeling.py --json` van beide).
3. Zet in het hoofdbestand van elke betrokken module een sectie "Wijziging in de indeling (<datum>)" met wat erbij kwam en wat
   wegging en per bestand in hoeveel functionaliteitsbestanden het in de oude en de nieuwe module wordt genoemd.
4. Schrijf `controle/indeling-nagelopen/doorgevoerd.md` met alle verplaatsingen en de bestanden die in hun nieuwe module nog
   nergens genoemd worden.

Bij het portaal: 55 bestanden verplaatst (43 scripts en 12 andere); 12 daarvan waren in hun nieuwe module nog niet beschreven.

## 5. De verplaatste bestanden beschrijven

Laat per ontvangende module een schrijver de bestanden beschrijven die erbij kwamen (de opdracht staat onderaan
[../opdracht-schrijver.md](../opdracht-schrijver.md)). Een nieuwe functionaliteit krijgt het eerstvolgende vrije nummer. In de oude
beschrijving komt alleen één alinea "Verplaatst" met een link; de oude tekst blijft staan. Draai daarna indeling, controle en index
opnieuw.

Bij het portaal: negen schrijvers, 13 nieuwe functionaliteiten, 1.324.661 tokens.

## Klaar als

Losseny heeft besloten, de indeling 0 fouten meldt, elk verplaatst bestand in zijn nieuwe module beschreven is en de open vragen in
het hoofdbestand staan.
