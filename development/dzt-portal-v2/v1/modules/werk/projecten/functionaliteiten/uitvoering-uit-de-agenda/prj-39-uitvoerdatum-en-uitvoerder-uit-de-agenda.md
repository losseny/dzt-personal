# PRJ-39 Uitvoerdatum en uitvoerder uit de agenda

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur leest een ronde de primaire agenda van de eigenaar, 120 dagen vooruit. Een zeker agenda-item op locatie zet de uitvoerdatum en de uitvoerder van een lopend project; bij twijfel komt er een vraag op het project. Nooit iets in de agenda, nooit mail of push.
- **Stand in v1:** achter de instelling `project_auto` met `uit`, `schaduw` of `aan`; de beginwaarde is `schaduw` (`migraties/1331-project-auto.sql:27`, `werk/projectauto.mjs:19`, `werk/projectauto.mjs:222-225`). In de schaduw legt hij alleen vast wat hij zou doen (stand `schaduw`) (`werk/projectauto.mjs:344-348`). Ook de vlag `werk` moet aan staan (`werk/projectauto.mjs:335`).
- **Wie:** geen gebruiker; de audit heeft actor `null` (`werk/projectauto.mjs:307`, `werk/projectauto.mjs:321`).
- **Schermen:** geen scherm voor de ronde. Het resultaat staat op de projectpagina: "(uit de agenda) · Ongedaan" bij de velden en een kaart Uit de agenda met de vragen (PRJ-40).
- **Routes, functie of taak:** achtergrondtaak `project-auto`, elk uur, alleen als `UREN_PG` niet gezet is (`server.mjs:2262`, `server.mjs:2363-2370`); `projectAutoRonde` (`werk/projectauto.mjs:332-357`); `planRonde` (`werk/projectauto.mjs:116-161`).
- **Regels:**
  - Een agenda die niet helemaal gelezen is, zet niets (`werk/projectauto.mjs:339`).
  - Een uitvoer-item: niet afgezegd of door de eigenaar afgeslagen, geen werkblok of potlood van DZT Mail, niet online (Meet-, Teams- of Zoom-link of het woord in titel of plek) en "Op locatie" in de titel, een hele dag of drie uur of langer (`isUitvoerItem`, `werk/projectauto.mjs:55-64`).
  - Welk project: de woorden van de klantnaam of de eigen woorden van de projectnaam staan helemaal in het item, zonder algemene woorden; een integrator valt af (`projectVoor`, `werk/projectauto.mjs:27-39`, `werk/projectauto.mjs:73-89`). Zeker en "sterk" (Op locatie of een plek in het item) zet; anders een vraag (`werk/projectauto.mjs:46`, `werk/projectauto.mjs:123-125`).
  - De datum: alleen als het veld leeg is, of de regel hem zelf zette en het item verschoof (`werk/projectauto.mjs:133-139`). Na Ongedaan of Nee komt hetzelfde item of dezelfde vraag niet terug (`werk/projectauto.mjs:128`, `werk/projectauto.mjs:144`).
  - De uitvoerder: alleen uit het ene uitvoer-item van het project, alleen als het veld leeg is: precies één genodigde van DZT, of de enige met strikt de meeste open taken, of zonder genodigde de enige collega met open taken (`uitvoerderVoor`, `werk/projectauto.mjs:96-106`, `werk/projectauto.mjs:147-157`). Kandidaten: het team met een adres van het eigen domein, zonder de eigenaar (`werk/projectauto.mjs:268-272`).
  - Lopende projecten: actief, niet afgerond, niet on hold, geen demo en niet van een klant met de eigen bedrijfsnaam (`LOPEND`, `werk/projectauto.mjs:261-265`).
  - Elke zet in een eigen transactie: vers lezen, schrijven met `row_version`, teruglezen; een fout in één actie stopt de rest niet (`werk/projectauto.mjs:287-311`, `werk/projectauto.mjs:350-354`). In log en audit alleen ids en codes (`werk/projectauto.mjs:10`, `server.mjs:2369`).
- **Gegevens:** leest de agenda via `leesAgenda` (`agenda.mjs`), `project`, `klant`, `gebruiker`, `projectfase`, `projectstap`, `project_auto`, `instelling`; schrijft `project` (`uitvoerdatum`, `uitvoerder_id`), `project_auto`, `audit_event`.
- **Toets:** zelftoets `werk/projectauto.mjs:474-597`; `werk/toets-projectauto.mjs:44-69`, `werk/toets-projectauto.mjs:122`.
- **Zekerheid:** `[gecontroleerd]`; de stand van `project_auto` in productie is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectAutoRonde`, `planRonde`, `isUitvoerItem`, `projectVoor`, `uitvoerderVoor`, `zet`, `vraag` | `werk/projectauto.mjs:332`, `werk/projectauto.mjs:116`, `werk/projectauto.mjs:55`, `werk/projectauto.mjs:73`, `werk/projectauto.mjs:96`, `werk/projectauto.mjs:287`, `werk/projectauto.mjs:313` |
| `elke('project-auto', …)` | `server.mjs:2365` |
