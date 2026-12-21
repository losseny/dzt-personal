# TPO-01 De volle toetsketen draaien

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één commando draait alle vaste controles en toetsen van het portaal na elkaar en zegt aan het eind in één regel of de keten groen of rood is.
- **Stand in v1:** aan. Het script `toets` in `package.json:16` start `toets-slot.mjs` met `toets-keten.mjs` als commando.
- **Wie:** wie een commando kan draaien in een werkmap van de repo (een ontwikkelaar of een agent). Geen rol of recht van het portaal.
- **Schermen:** geen scherm; alleen de opdrachtregel (`npm run toets`).
- **Routes, functie of taak:** geen route; het script `toets-keten.mjs` (57 regels, helemaal). Het wordt gestart door `toets-slot.mjs` (zie [TPO-02](tpo-02-een-keten-tegelijk-het-toetsslot.md)).
- **Regels:**
  - De stappen komen uit `package.json`: eerst de commando's van `toets:bouw`, dan die van `toets:keten`, elk gesplitst op `&&` (`toets-keten.mjs:11-12`, `package.json:17-18`).
  - Op het meetpunt zijn dat 2 stappen uit `toets:bouw` en 149 uit `toets:keten`, samen 151 (eigen telling van de `&&` in `package.json:17-18` op 20 december 2026).
  - De eerste stap is `node bouwpoort.mjs`, de tweede `node uitrol-toets.mjs`, de derde `node sql-poort.mjs`, de vierde `npm audit --audit-level=critical`, de vijfde `node toets.mjs` (`package.json:17-18`).
  - Elke stap draait als eigen proces via de shell, met de uitvoer direct naar het scherm (`toets-keten.mjs:45`).
  - De eerste stap die niet met exitcode 0 eindigt, stopt de keten. De melding is een kruisje (teken U+2717) en dan `keten rood bij stap n van N: <commando>` met de duur en de aanwijzing voor `--vanaf`; de exitcode is die van de stap of 1 (`toets-keten.mjs:46-52`).
  - Een volledige groene run eindigt met een vinkje (teken U+2713) en dan `keten groen (<aantal> stappen, <duur>, <8 tekens van de commit>)`; bij ongecommit werk staat er `met ongecommit werk` achter (`toets-keten.mjs:57`).
  - De commit en de stand van de werkmap komen uit `git rev-parse HEAD` en `git status --porcelain`; faalt `git`, dan is het antwoord een lege tekst (`toets-keten.mjs:14`, `toets-keten.mjs:25`).
- **Gegevens:** geen tabellen. Schrijft `logs/toets-tijden.jsonl` (zie [TPO-06](tpo-06-tijd-per-stap-vastleggen.md)); leest `package.json` en `.nvmrc`.
- **Toets:** geen toets gevonden voor `toets-keten.mjs` zelf.
- **Zekerheid:** `[gecontroleerd]`. De keten is niet gedraaid; hoe lang hij duurt is alleen uit de documentatie bekend (`docs/handboek/uitrollen.md:53`) `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De lijst `stappen` | `toets-keten.mjs:12` |
| De lus over de stappen | `toets-keten.mjs:43-53` |
| De eindregel groen | `toets-keten.mjs:57` |
| De scripts `toets`, `toets:bouw`, `toets:keten` | `package.json:16-18` |
