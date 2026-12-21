# Stap 10: afronden

Stap van de skill [plan-van-aanpak](../SKILL.md). Vorige: [09-risicos-en-open-punten.md](09-risicos-en-open-punten.md).

**Wat je doet:** de stand vastleggen en zeggen wat er ligt. **Wat je bereikt:** Losseny kan verder zonder deze sessie.

## `roadmap.md`

- De status en de stand bovenaan: wat is besloten, wat is een voorstel, wat wacht waarop.
- De tabel Plan met per stap de stand en het bestand.
- De tabel van wat er in de map staat.
- Het logboek, met bij elk besluit het citaat.

## Het eindverslag

Zeg wat er ligt tegenover wat er moest liggen, in een tabel. Zeg wat niet is gedaan, wat op iets wacht en wat het vervolg is.

## Git

- Werk per stap in een eigen worktree. **Controleer voor je er een maakt in welke map je staat:** bij het portaal maakte Claude er
  een aan in een andere repo, omdat hij daar net in las. Ga eerst terug naar dzt-personal.
- Een nieuwe worktree begint bij `origin/main`: zet hem eerst gelijk met de lokale `main` (`git merge --ff-only main`).
- Samenvoegen in `main` alleen op het woord van Losseny, elke keer opnieuw vragen. Lukt een fast-forward niet omdat een andere sessie
  `main` heeft bijgewerkt, voeg dan samen met een gewone merge en zeg dat erbij.
- **Ruim de worktree pas op nadat de samenvoeging is gelukt.** Zet opruimen niet in hetzelfde commando achter het samenvoegen.
- Pushen doet Losseny zelf.

## Controles voor elke commit

De links en de emoji's volgens `CLAUDE.md` §10 en zoeken op een komma voor "en". Draai `milestones.py` opnieuw na elke wijziging in
de features.

## Geheugen

Werk het geheugen over het project bij met de besluiten, zodat een volgende sessie op de stand begint.

## Klaar als

Alles in `main` staat op het woord van Losseny en `roadmap.md` de stand en de open punten noemt.
