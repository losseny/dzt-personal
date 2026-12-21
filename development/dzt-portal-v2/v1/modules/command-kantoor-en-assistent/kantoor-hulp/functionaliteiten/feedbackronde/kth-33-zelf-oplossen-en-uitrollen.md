# KTH-33 Zelf oplossen en uitrollen: maak en uitrol

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee vaste commando's voor de feedbackronde. `maak` zet een eigen werkkopie (worktree) op een eigen branch per melding klaar. `uitrol` voegt een kleine fix samen in de productiebranch na de volle toetsketen, herstart de dienst en controleert of hij weer antwoordt.
- **Stand in v1:** aan als script; alleen lokaal op de Windows-server (`cmd`, `powershell`, `kantoor/feedback-werk.mjs:31`, `kantoor/feedback-werk.mjs:51-53`). `[gecontroleerd]`.
- **Wie:** wie het script lokaal mag draaien; de controle op de melder gebruikt de databaserol `eigenaar` (`kantoor/feedback-werk.mjs:21-24`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node kantoor/feedback-werk.mjs maak <id>` en `node kantoor/feedback-werk.mjs uitrol <id>` (`kantoor/feedback-werk.mjs:4-7`, `kantoor/feedback-werk.mjs:27-57`).
- **Regels:**
  - `id` een getal van hooguit negen cijfers, anders `{ ok: false, stap: 'invoer' }` (`kantoor/feedback-werk.mjs:17`).
  - Een melding die alleen een oordeel mag krijgen, weigert (KTH-32, `kantoor/feedback-werk.mjs:19-25`).
  - `maak`: bestaat de werkkopie al, dan `bestond: true`; anders `git worktree add` op een nieuwe branch `feedback-<id>` vanaf `module-1-uren` en twee junctions naar de productiemap (`kantoor/feedback-werk.mjs:27-33`). De paden en de naam van de productiemap staan vast in de code (`kantoor/feedback-werk.mjs:13`, `kantoor/feedback-werk.mjs:18`).
  - `uitrol` stopt zonder samenvoegen als: de werkkopie ontbreekt; er niet-gecommit werk in de werkkopie staat; productie niet-gecommit werk heeft; de fix een nieuwe migratie toevoegt; een rebase botst; de toetsketen niet slaagt of het eindwoord "keten groen" ontbreekt; productie tijdens de toets verschoof (`kantoor/feedback-werk.mjs:36-48`).
  - Daarna `merge --ff-only` in productie, herstart van de geplande taak van de dienst en tot veertig keer om de twee seconden `GET /api/health` op de lokale poort (`kantoor/feedback-werk.mjs:49-53`); de werkkopie en de branch gaan weg, ook als dat mislukt telt het niet (`kantoor/feedback-werk.mjs:54`).
  - Uitvoer is JSON `{ ok, commit }` of `{ ok: false, stap, fout }` met exitcode 0 of 1 (`kantoor/feedback-werk.mjs:15`, `kantoor/feedback-werk.mjs:55`).
  - Het script kijkt niet naar de tijdstippen voor uitrollen uit `CLAUDE.md:85-88` (zie [verschillen](../../verschillen-documentatie-en-code.md)).
- **Gegevens:** leest `feedback`, `gebruiker`; verandert de git-repo van productie en herstart de dienst.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor het script; of de ronde het gebruikt is `[onbekend]` (de instructie staat buiten de repo, `CLAUDE.md:3997`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maak` | `kantoor/feedback-werk.mjs:27` |
| `uitrol` | `kantoor/feedback-werk.mjs:35` |
| `PROD`, werkkopie, herstart | `kantoor/feedback-werk.mjs:13`, `kantoor/feedback-werk.mjs:18`, `kantoor/feedback-werk.mjs:51` |
