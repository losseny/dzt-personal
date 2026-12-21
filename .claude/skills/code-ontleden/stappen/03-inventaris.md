# Stap 3: de kale inventaris uit de code

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [02-meetpunt.md](02-meetpunt.md). Volgende: [04-indeling.md](04-indeling.md).

**Wat je doet:** met een script lijsten uit de code halen. **Wat je bereikt:** je weet wat er is voordat iemand gaat beschrijven,
en je hebt later de maat voor de controle op volledigheid.

## Het script

`scripts/inventaris.py` (kopieer het uit de skill naar `<map van het project>/scripts/`). Het leest alleen, weigert op een andere
commit of met gewijzigde bestanden en schrijft in `inventaris/`. Draaien:

```bash
python3 -I <map van het project>/scripts/inventaris.py <pad van de kopie> <eerste acht tekens van de commit>
```

## Aanpassen per project

Het sjabloon zoekt op de patronen van DZT-portaal v1. Kijk voor het nieuwe project eerst met zoeken in de kopie hoe elk onderdeel
is geschreven en pas het blok in het script aan. Haal weg wat niet geldt en voeg toe wat dit project wel heeft.

| Lijst | Wat je zoekt | Het patroon bij het portaal |
|---|---|---|
| modules | mappen op het hoogste niveau en losse bestanden, met regels en aantallen | `git ls-files` |
| routes | waar de buitenwereld binnenkomt: HTTP-routes, opdrachten van een CLI, berichten, eindpunten van een agent | de tekst `'METHODE /pad'` gevolgd door `(` of `:` |
| tabellen | het datamodel: tabellen, verzamelingen, bestanden die als opslag dienen | `CREATE TABLE` in de migraties; gebruik via `FROM`, `JOIN`, `INTO`, `UPDATE` |
| achtergrondtaken | wat zonder gebruiker draait: timers, rondes, diensten, geplande taken | `elke('naam', interval, ronde)` |
| vlaggen | schakelaars die gedrag aan of uit zetten | `INSERT INTO feature_flag` en `vlag(db, 'sleutel')` |
| rechten | wie wat mag: rollen en permissies | `INSERT INTO rol_permissie` |
| schermen | wat een gebruiker ziet: pagina's, vensters, schermen van een app | `.html`-bestanden en de tabel met paden in de server |
| koppeling met Claude | tools die een model kan aanroepen | `registerTool('naam'` |
| extern | adressen van diensten buiten het systeem | `https://<host>` |
| toetsen | toetsbestanden en of ze in de keten staan | `toets` in de naam; `package.json` |

Voor een systeem dat geen webapp is (een agent op een apparaat, een dienst, een bibliotheek): vervang routes door de ingangen die
het wel heeft (opdrachten, berichten, API van de bibliotheek, hooks) en schermen door wat de gebruiker ervan ziet. Vraag bij twijfel
aan Losseny welke lijsten voor dit project tellen.

## Regels voor de lijsten

- Elke lijst zegt bovenaan: het meetpunt, het patroon en wat het patroon kan missen. Wat hier staat is `[gecontroleerd]`; of de
  lijst volledig is, is `[onbekend]`.
- Geen megabestanden: een lange lijst per map of per groep verdelen (bij het portaal: `inventaris/routes/<map>.md`, 70 bestanden).
- Het script maakt zelf `inventaris/inventaris.md` met de aantallen. Tik aantallen nooit over met de hand.
- Wat het script niet kan weten (de stand in productie, welke flags aan staan): `[onbekend]`, met de plek waar het wel staat.

## Steekproef

Lees de lijsten na op onzin: tabellen zonder gebruik, flags zonder rij, taken zonder soort. Bij het portaal vond de proefmodule een
fout in het script (flags in een `INSERT` met meerdere rijen werden gemist doordat een puntkomma in een toelichting het blok afkapte).
Herstel het script, niet de lijst.

## Klaar als

De lijsten in `inventaris/` staan, het script op een andere commit weigert en de aantallen in het hoofdbestand uit het script komen.

Uitkomst bij het portaal: 751 routes, 349 tabellen, 97 aanroepen van achtergrondtaken, 138 flags, 39 permissies, 26 pagina's, 109
tools, 46 hosts, 148 toetsbestanden.
