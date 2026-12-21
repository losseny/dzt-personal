# KNS-32 De weekwachtrij met score en capaciteit

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle LinkedIn-leads die nog niet benaderd zijn, gerangschikt op een score van 0 tot 100 met de opbouw erbij, met een streep na de capaciteit per week. De eigenaar keurt de leads boven de streep in één keer goed en zet de capaciteit.
- **Stand in v1:** achter de flag `salesapp` (beginwaarde false, `migraties/1030-salesapp.sql:6-8`; `acquisitie/routes.mjs:27`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar), nooit het agent-account; anders 404 (`acquisitie/routes.mjs:27`). Het scherm toont dan "Acquisitie is alleen voor de eigenaar." (`salesapp/salesapp.js:396`).
- **Schermen:** DZT Sales › Acquisitie, kaart Wachtrij (`salesapp/salesapp.js:437-449`).
- **Routes, functie of taak:** `GET /api/acquisitie`, het deel `wachtrij` (`acquisitie/routes.mjs:55`); `POST /api/acquisitie` met `wachtrij { ids }` (`acquisitie/routes.mjs:84-97`) of `capaciteit n` (`acquisitie/routes.mjs:98-103`); `score`, `watHelpt`, `redenZin`, `wachtrij` (`acquisitie/kern.mjs:27-73`).
- **Regels:** score = fit (match 40, twijfel 15) + signaal (tot 40, lineair minder tot 0 na 90 dagen, maal directheid hoog 1, midden 0,7, laag 0,4) + warmte (introductie 20, pipeline 10) (`acquisitie/kern.mjs:7`, `acquisitie/kern.mjs:10`, `acquisitie/kern.mjs:27-41`). In de wachtrij staan leads met status `voorstel` of `akkoord` die zich niet afmeldden (`acquisitie/kern.mjs:15`, `acquisitie/kern.mjs:64`). Deze week goedgekeurd eerst, dan score, dan de oudste (`acquisitie/kern.mjs:70`). Onder de streep staat wat zou helpen (`acquisitie/kern.mjs:44-53`, `salesapp/salesapp.js:429`). Goedkeuren: hooguit de capaciteit, alleen niet-benaderde en niet-afgemelde leads (anders 409); een nieuwe keuze vervangt die van deze week (`acquisitie/routes.mjs:86-94`). De week is de maandag (`acquisitie/kern.mjs:20-24`, `migraties/1065-acquisitie.sql:51`). Capaciteit 1 tot 50, opgeslagen in `instelling` sleutel `acquisitie`, standaard 10 (`acquisitie/routes.mjs:28`, `acquisitie/routes.mjs:99-100`, `migraties/1065-acquisitie.sql:56`). Audit `acquisitie.wachtrij` met het aantal, `acquisitie.capaciteit` met de waarde (`acquisitie/routes.mjs:95`, `acquisitie/routes.mjs:101`). Er wordt niets verstuurd (`acquisitie/routes.mjs:3`).
- **Gegevens:** leest `kantoor_lead`, `acquisitie_lead`, `instelling`; schrijft `acquisitie_lead` (`week`, `goedgekeurd_op`), `instelling`, `audit_event`.
- **Toets:** `acquisitie/toets.mjs:23`, `acquisitie/toets.mjs:102`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `score`, `watHelpt`, `wachtrij`, `maandag` | `acquisitie/kern.mjs:27`, `acquisitie/kern.mjs:44`, `acquisitie/kern.mjs:62`, `acquisitie/kern.mjs:20` |
| `wachtrijKaart` | `salesapp/salesapp.js:437` |
