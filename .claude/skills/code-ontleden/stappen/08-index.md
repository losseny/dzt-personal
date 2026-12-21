# Stap 8: de index van alle functionaliteiten

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [07-controle.md](07-controle.md). Volgende: [09-meldingen-en-verplaatsen.md](09-meldingen-en-verplaatsen.md).

**Wat je doet:** één lijst van alle functionaliteiten maken. **Wat je bereikt:** één ingang op alles wat het systeem doet.

```bash
python3 -I <map van het project>/scripts/index.py
```

Het script leest alleen in `modules/` en schrijft `index/index.md` (een regel per module) en per domein `index/<domein>.md` (per
functionaliteit de code, de naam en de stand, met een link). De naam komt uit de kop `# CODE-NN naam`, de stand uit de regel
`- **Stand in v1:**`. Een bestand in `functionaliteiten/` zonder die kop komt op een lijst onderaan.

Draai het opnieuw na elke wijziging in de modules. Bij het portaal: 1980 functionaliteiten in 55 modules.

De lijsten per domein zijn bij het portaal 150 tot 400 regels. Of ze verder verdeeld moeten worden is een vraag aan Losseny.

## Klaar als

`index/` staat en het totaal in het hoofdbestand uit het script komt.
