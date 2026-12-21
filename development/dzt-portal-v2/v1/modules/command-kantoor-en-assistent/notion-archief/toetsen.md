# Notion-archief: toetsen

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `notion-archief/toets.mjs` | ja (`package.json:18`, `node notion-archief/toets.mjs`) | Met een toetsdatabase en een nep-Notion, niets naar buiten (`notion-archief/toets.mjs:1`, `notion-archief/toets.mjs:4-6`). De app-rol mag niet in het archief (`notion-archief/toets.mjs:13-14`). Puur: `titelVan` en `bestandenUit` (`notion-archief/toets.mjs:50-52`). Eerste ronde: alles erin op elke diepte, bestanden gedownload of als link, opmerkingen alleen bij een losse pagina, een fout bewaard, het bestand uit een veld via de vers gelezen pagina (`notion-archief/toets.mjs:54-68`). Tweede ronde: overslaan, opnieuw proberen, alleen het mislukte bestand opnieuw (`notion-archief/toets.mjs:70-77`). Veranderd in Notion: opnieuw gelezen; een bestand dat er al is blijft (`notion-archief/toets.mjs:78-82`). De client wacht bij 429 (`notion-archief/toets.mjs:84-87`). Migratie 1211 heen, terug en weer heen, alleen als 1211 de laatste is (`notion-archief/toets.mjs:89-94`) |

In `bouwpoort.json:60` staat voor deze toets een nulmeting van 3 vaste datums; vaste datums staan op `notion-archief/toets.mjs:18`,
`notion-archief/toets.mjs:20` en `notion-archief/toets.mjs:79`.

Toetsen van andere modules die het archief vullen en de rechten opnieuw controleren: `bedrijf/toets.mjs:58-73`,
`klanten/toets-crm.mjs:45`, `klanten/toets-crm.mjs:66`, `ketens/toets-db.mjs:28`, `strategie/toets.mjs:63-71`.

## Wat de toetsen niet dekken

- Het startblok op de opdrachtregel, `--alles` en het eindoverzicht (`notion-archief/archiveer.mjs:154-167`).
- De grens van 100 MB en de fout `te_groot` (`notion-archief/archiveer.mjs:88-90`).
- De zes pogingen, het wachten na een netwerkfout en `notion_onbereikbaar` (`notion-archief/archiveer.mjs:23-34`).
- Bladeren met `has_more` (de nep-Notion geeft altijd `has_more: false`, `notion-archief/toets.mjs:38-39`, `notion-archief/toets.mjs:45`).
- Een mislukte omzetting naar tekst of mislukte opmerkingen (`tel.onvolledig` is in de toets steeds 0, `notion-archief/toets.mjs:57`).
- Een object met de soort `database` in plaats van `data_source` (de toets gebruikt alleen `data_source`, `notion-archief/toets.mjs:22`).
- Op het meetpunt wordt het blok met de terugmigratie overgeslagen, omdat 1211 niet de laatste migratie is (`notion-archief/toets.mjs:90`;
  `migraties/1650-autovacuum-drukke-tabellen.sql` bestaat).
