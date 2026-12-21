# PRJ-40 Ongedaan, een kandidaat kiezen of Nee op wat uit de agenda komt

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een veld dat de regel uit de agenda zette ongedaan maken, of op een vraag een van de voorgestelde datums of collega's kiezen, of Nee zeggen.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectauto.mjs:363`); er is alleen iets te doen als de ronde iets zette of vroeg (PRJ-39).
- **Wie:** `werk.gebruiken`, geen agent, stagiair, partner of marketing (`werk/projectauto.mjs:361-363`). Het scherm toont Ongedaan en de vragen alleen op een open project en niet aan een partner (`werk/scherm.js:2200-2201`, `werk/scherm.js:2226`).
- **Schermen:** Werk, projectpagina: "(uit de agenda) · Ongedaan" bij Uitvoering en Uitvoerder (`uitAgenda`, `werk/scherm.js:4418`); kaart Uit de agenda met een knop per kandidaat en Nee (`agendaVraagKaart`, `werk/scherm.js:4431-4439`).
- **Routes, functie of taak:** `POST /api/projectauto/:id` met `actie` `ongedaan`, `kies` of `nee` (`werk/projectauto.mjs:383-416`).
- **Regels:**
  - De rij moet een veld `uitvoerdatum` of `uitvoerder_id` hebben; het project is niet afgerond (`werk/projectauto.mjs:386-389`).
  - Ongedaan: alleen een rij met stand `gezet` en zolang het veld nog dezelfde waarde heeft; het veld wordt leeg en de rij `ongedaan` (`werk/projectauto.mjs:394-398`).
  - Nee: alleen een open vraag; de rij wordt `afgewezen` (`werk/projectauto.mjs:399-401`).
  - Kies: alleen een waarde uit de kandidaten en alleen als het veld nog leeg is; een uitvoerder moet in het team zitten. Dezelfde datum als vraag bij een ander project is daarmee ook beantwoord (`werk/projectauto.mjs:402-412`).
  - Audit `project.auto_<actie>` (`werk/projectauto.mjs:414`).
- **Gegevens:** schrijft `project_auto`, `project`, `audit_event`.
- **Toets:** `werk/toets-projectauto.mjs:89-121`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectauto/:id'`, `NIET_HOME` | `werk/projectauto.mjs:383`, `werk/projectauto.mjs:361` |
| `agendaActie`, `uitAgenda`, `agendaVraagKaart` | `werk/scherm.js:4412`, `werk/scherm.js:4418`, `werk/scherm.js:4431` |
