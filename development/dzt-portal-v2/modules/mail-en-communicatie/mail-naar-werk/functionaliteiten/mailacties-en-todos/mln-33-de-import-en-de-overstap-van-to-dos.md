# MLN-33 De import en de overstap van to-do's

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** eenmalig op de server: alle to-do's uit Notion overnemen in de tabel `todo`, de flag aanzetten en nog eens overnemen wat in die tijd in Notion veranderde.
- **Stand in v1:** aan als opdrachtregel (`mail/todo-db.mjs:140-159`). `[gecontroleerd]`.
- **Wie:** wie het op de server draait; de database opent met de rol `eigenaar` (`mail/todo-db.mjs:146`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node mail/todo-db.mjs --overstap` of `--import` (`mail/todo-db.mjs:142`); `importTodos` (`mail/todo-db.mjs:113-138`).
- **Regels:**
  - Elke pagina, ook afgerond, met de tekst op de pagina (hooguit 60000 tekens) als `metInhoud` aan staat (`mail/todo-db.mjs:113-128`).
  - Upsert op id; een rij die hier na de laatste bewerking in Notion is bewerkt, blijft staan (`mail/todo-db.mjs:129-133`).
  - Prullenbak of archief in Notion wordt `weg` (`mail/todo-db.mjs:132`).
  - `--overstap`: import, de flag `todo.postgres` aan, daarna wat sinds een minuut voor de start veranderde (`mail/todo-db.mjs:149-155`). `--import` laat de flag zoals hij is (`mail/todo-db.mjs:141`).
  - Aan het eind tellingen van alle, open en privé to-do's (`mail/todo-db.mjs:156-157`).
  - De sleutel komt uit het geheim `notion-cc` (`mail/todo-db.mjs:148`).
- **Gegevens:** schrijft `todo`, `feature_flag`.
- **Toets:** `mail/toets-todo-db.mjs:85-97`.
- **Zekerheid:** `[gecontroleerd]`. Of en wanneer de overstap in productie is gedaan is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importTodos`, de opdrachtregel | `mail/todo-db.mjs:113`, `mail/todo-db.mjs:142` |
