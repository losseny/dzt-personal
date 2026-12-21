# Mail naar werk: toetsen

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten (`toets:keten`) | Wat het dekt |
|---|---|---|
| `mail/toets-mailronde.mjs` | ja (`package.json:18`); ook `npm run toets:mailronde` (`package.json:45`) | De mailronde tegen een toetsdatabase: begint in de schaduw, tijdvak, filter, ontdubbelen, keuring van het model, schaduw schrijft niets, aan schrijft met de conventie, Uit mail en verplaatsen (`mail/toets-mailronde.mjs:1-3`) |
| `mail/koppelregel-toets.mjs` | niet los; geladen door `mail/toets.mjs:9` | `kies` en `naamKern` zonder database (`mail/koppelregel-toets.mjs:1`) |
| `mail/toets-todo-db.mjs` | ja (`package.json:18`) | Kleine to-do's in PostgreSQL: filters, vlag uit en aan, de schrijvers, heropenen, pagina's, de import, de migratie heen en terug (`mail/toets-todo-db.mjs:1-2`, `mail/toets-todo-db.mjs:17-99`) |
| `mail/toets.mjs` (deel) | ja | Uitvoerder todo (`871-891`, `1223-1288`), afsluiting (`1295-1320`), teamticket (`1328-1371`), label (`1872-1896`), potlood (`1943-2056`), werkblok en planblok (`2289-2712`), koppelregel in de schaduw (`3633-3637`), projectlog (`3656-3687`), Werk project bij (`3692-3707`), bijlagen (`3711-3728`) |
| `kantoor/toets-prijsaanvraag.mjs` (deel) | ja | De tak `offertewijziging` van de uitvoerder `voerActiesUit` met een nep-model: stand `gedaan`, doel en markering op de actie, geen tweede paar (`kantoor/toets-prijsaanvraag.mjs:399-422`). Wat de toets verder over de offertewijziging dekt, staat sinds 21 december 2026 bij mail-weging-en-concepten ([toetsen](../mail-weging-en-concepten/toetsen.md)) |
| `vandaag/toets.mjs` (deel) | ja (`package.json:18`) | `maakLosseTodo` (`vandaag/toets.mjs:365`) |

Van de toetsbestanden zijn alleen de koppen van de blokken en de regels hierboven gelezen, niet elke bewering.

Niet gedekt in de gelezen koppen:

- De opdrachtregels `node mail/mailronde.mjs` en `node mail/todo-db.mjs --overstap` (wel `importTodos`).
- `koppelVoorstel`, `naZijnKeuze` en `klantSleutels`.
- `projectlogOngedaan` en de route `POST /api/projectlog/:id/ongedaan`.
- Het koppelen door de koppelregel met beleid `aan`: de hoofdtoets draait hem alleen in de schaduw (`mail/toets.mjs:3633-3636`).
