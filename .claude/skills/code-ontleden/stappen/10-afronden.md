# Stap 10: afronden en overdragen

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [09-meldingen-en-verplaatsen.md](09-meldingen-en-verplaatsen.md).

**Wat je doet:** het werk op zijn plek zetten en eerlijk zeggen wat er ligt. **Wat je bereikt:** Losseny kan ermee verder zonder
deze sessie.

## De mappen

Bij het portaal (besluit Losseny, 21 december 2026):

```
development/<project>-v2/
  <project>-v2.md        het begin: stand, wat staat waar, besluiten, logboek
  v1/                    de ontleding
    v1.md                stand, besluiten over het ontleden, plan, open vragen, logboek
    aanpak/  inventaris/  modules/  index/  controle/  scripts/
  roadmap/               het plan van aanpak voor de nieuwe versie; pas beginnen als Losseny dat zegt
```

De scripts rekenen hun paden vanaf de map boven `scripts/`; ze werken dus ook na een verhuizing. Pas wel de paden in de
gebruiksregels en in `aanpak/aanpak.md` aan en draai de linkcontrole van `CLAUDE.md` §10.

## Het eindverslag

Zeg in het verslag en in het hoofdbestand:

- **Wat er ligt:** het aantal modules, functionaliteiten en bestanden, met de plek.
- **Wat is nagelopen:** de uitkomst van de controle en wat je zelf in de code hebt geopend.
- **Wat niet is gedaan:** geen tweede lezer; welke beschrijvingen op de zelfcontrole van een schrijver leunen; wat alleen op de
  koppen is gelezen (toetsen); welke bestanden te lang zijn; wat niet is gepusht.
- **Wat onderweg misging** en wat het kostte.
- **De open vragen** aan Losseny, in het hoofdbestand.

## Git

Werk in een eigen worktree. Samenvoegen in `main` alleen op het woord van Losseny, elke keer opnieuw vragen; daarna de worktree en
de branch opruimen. Pushen doet Losseny zelf. Een nieuwe worktree begint bij `origin/main`: zet hem eerst gelijk met de lokale
`main` (`git merge --ff-only main`) als die verder is.

## Geheugen en regels

Leg vast wat blijvend is: een besluit dat voor volgende sessies geldt in het geheugen, een nieuwe regel voor dzt-personal in
`CLAUDE.md` met een regel in het logboek.

## Klaar als

Alles in `main` staat op het woord van Losseny, het hoofdbestand de stand en de open vragen noemt en de worktree is opgeruimd.
