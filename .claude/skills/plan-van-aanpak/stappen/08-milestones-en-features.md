# Stap 8: de milestones en de features

Stap van de skill [plan-van-aanpak](../SKILL.md). Vorige: [07-techniek-en-opbouw.md](07-techniek-en-opbouw.md). Volgende: [09-risicos-en-open-punten.md](09-risicos-en-open-punten.md).

**Wat je doet:** het werk indelen in milestones en features. **Wat je bereikt:** de eigenlijke roadmap, met het bewijs dat niets van
de oude versie is vergeten.

## 1. De milestones

Een milestone is een bak met gerelateerde features, met een zin die zegt wanneer hij af is. Stel de bakken en hun volgorde voor:

1. Het fundament (de template, inloggen en rechten, de schil, het datamodel, uitrollen).
2. De kernmodules uit de afbakening.
3. Het moment waarop de oude versie voor de kern wordt overgenomen: een milestone met nieuw werk.
4. De overige modules, per domein.

De indeling staat in `roadmap/scripts/milestones.py` (de lijst `MILESTONES`: map, titel, klaar als, modules). Elke module die meegaat
staat in precies één milestone; modules die niet meegaan staan in `NIET_MEE`.

## 2. De features

Een feature staat onder een milestone, in de map van de module waar hij uit komt:
`milestones/<milestone>/<module>/<korte-naam>.md`, volgens [../sjabloon-feature.md](../sjabloon-feature.md).

- De groepen waarin de ontleding de functionaliteiten zet zijn het begin; een schrijver splitst en voegt samen waar nodig.
- **Eén schrijver per domein** (een agent), met de opdracht uit [../opdracht-feature-schrijver.md](../opdracht-feature-schrijver.md)
  en het werkscript [../werkstroom-features.js](../werkstroom-features.js). De schrijvers lezen de ontleding en de afbakening, geen
  code. Vraag vooraf of het mag, met welk model en hoeveel tegelijk (bij het portaal: Opus, twee tegelijk).
- De werklijst per domein komt uit `milestones.py --json`.
- **Nieuw werk** zonder module van de oude versie (de overname, een nieuw onderdeel) schrijft Claude zelf in
  `milestones/<milestone>/nieuw/`.

## 3. De controle

```bash
python3 -I <map van het project>/roadmap/scripts/milestones.py
```

Het script maakt `milestones.md`, per milestone een hoofdbestand met de features per module en `controle.md`. Het telt hoeveel
functionaliteiten die meegaan bij precies één feature staan, bij geen en bij meer dan één. Ga niet verder voor de laatste twee nul
zijn. Functionaliteiten die na een verplaatsing in de ontleding alleen nog een verwijzing zijn tellen niet mee.

## 4. De twijfelgevallen

De schrijvers melden waar ze twijfelden. Zet die per domein in `milestones/twijfelgevallen/`, letterlijk, zonder paden van de machine.
Het zijn meldingen, geen besluiten.

## 5. De tasks

Maak ze niet. Ze komen in het gekozen takensysteem als het werk aan een feature begint.

## Wat je eerlijk zegt

- De schrijvers lazen geen code: de features zijn zo goed als de ontleding.
- Hoeveel features je zelf inhoudelijk hebt gelezen.
- De verwijzingen onder "Hangt af van" zijn deels inschattingen van de schrijvers.
- Wat het kostte.

Bij het portaal: 18 milestones, 353 features, alle 1946 functionaliteiten bij precies één feature, 82 twijfelgevallen; de twaalf
schrijvers gebruikten samen 1.411.367 tokens.

## Klaar als

De controle nul ontbrekende en nul dubbele functionaliteiten geeft en Losseny de milestones en hun volgorde heeft goedgekeurd.
