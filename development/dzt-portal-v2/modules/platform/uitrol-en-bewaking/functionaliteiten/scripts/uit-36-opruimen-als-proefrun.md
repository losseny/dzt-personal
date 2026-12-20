# UIT-36 Opruimen als proefrun

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `node scripts/opruimen.mjs` toont welke worktrees, takken en losse mappen rond de productiemap weg zouden kunnen, met per stuk de reden en het commando. Het verwijdert niets.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft op de server; het script kijkt altijd naar de vaste productiemap, vanuit welke map het ook start (`scripts/opruimen.mjs:2`, `scripts/opruimen.mjs:9`).
- **Schermen:** geen scherm; uitvoer in twee lijsten, "Kan weg" en "Blijft" (`scripts/opruimen.mjs:76-79`).
- **Routes, functie of taak:** geen route; het script `scripts/opruimen.mjs`.
- **Regels:**
  - Een worktree kan weg als de map niet meer bestaat, of als hij schoon is, een tak heeft, die tak in `module-1-uren` is samengevoegd en hij 3 dagen of langer niet is aangeraakt (`scripts/opruimen.mjs:9`, `scripts/opruimen.mjs:34-43`).
  - Een tak zonder worktree kan weg als hij is samengevoegd en 3 dagen of langer stil is; `main` blijft altijd, met de aantekening dat de eigenaar daarover kiest (`scripts/opruimen.mjs:46-52`).
  - Losse mappen `C:\dzt-uren-*` en mappen onder `.claude\worktrees` in productie die geen worktree zijn: het toetscluster blijft, een map met een eigen `.git` blijft, de rest kan weg na 3 dagen (`scripts/opruimen.mjs:54-67`).
  - De grootte van een map wordt geteld zonder door koppelingen (junctions) te gaan (`scripts/opruimen.mjs:14-24`).
  - De slotregel waarschuwt tegen `Remove-Item` op een worktree (`scripts/opruimen.mjs:79`).
- **Gegevens:** geen tabellen; de git-repo en de schijf.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Worktrees | `scripts/opruimen.mjs:26-43` |
| Takken | `scripts/opruimen.mjs:45-52` |
| Losse mappen | `scripts/opruimen.mjs:54-67` |
