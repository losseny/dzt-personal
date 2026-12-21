# PRV-08 Fit: de coach per push in de ochtend en de avond

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een push naar de toestellen van de eigenaar in twee momenten: de ochtend (het plan van vandaag) en de avond (de training
  van morgen, de vraag naar de check-in). Met een zin uit een eigen bibliotheek. Geen model.
- **Stand in v1:** achter drie flags: `cc.fit` (false, `migraties/502-fit.sql:159`) en per moment `cc.push.fit-ochtend` en
  `cc.push.fit-avond` (beide false, `migraties/503-fit-coach.sql:8-9`). De taak loopt altijd en doet buiten de momenten niets.
- **Wie:** de taak, voor de eigenaar.
- **Schermen:** geen scherm; een tik op de push opent Command `#fit` (`fit/coachkern.mjs:51`).
- **Routes, functie of taak:** achtergrondtaak `fit-coach`, elke `60_000` ms (`server.mjs:2051-2052`); `maakFitCoach` en `tik`
  (`fit/coach.mjs:53-122`); `planFitBericht` (`fit/coachkern.mjs:481`), `magFitPush` (`fit/coachkern.mjs:85-97`), `fitPush`
  (`fit/coachkern.mjs:359`).
- **Regels:**
  - Momenten: 07:00 tot 08:00 en vanaf 20:30 in Amsterdam (`fit/coachkern.mjs:53-55`, `fit/coachkern.mjs:72-80`); buiten een moment
    wordt niets gelezen (`fit/coach.mjs:60-61`).
  - Stille uren 22:00 tot 07:00; de avond niet later dan een kwartier voor de stille uren (`fit/coachkern.mjs:45`, `fit/coachkern.mjs:92-95`).
  - Hooguit twee Fit-berichten per dag (`fit/coachkern.mjs:49`) en één per moment per dag: de sleutel in `push_dag` gaat vóór het
    versturen in (`fit/coach.mjs:64-66`, `fit/coach.mjs:97`); ook als niets aankwam blijft die staan (`fit/coach.mjs:115-117`).
  - Vlak voor het versturen leest de taak de schakelaars opnieuw; staan ze uit, dan gaat de sleutel weg (`fit/coach.mjs:98-103`).
  - "Niets te melden" wordt vijftien minuten onthouden, in het geheugen van het proces (`fit/coach.mjs:23`, `fit/coach.mjs:56`,
    `fit/coach.mjs:78-81`).
  - De zinnenbibliotheek staat buiten git (`fit/coach.mjs:26`); elke zin wordt gekeurd (`fit/coach.mjs:29-41`, `fit/coachkern.mjs:265`);
    dezelfde zin komt veertien dagen niet terug (`fit/coachkern.mjs:61`, `fit/coach.mjs:89`).
  - Op het vergrendelscherm geen naam of plek uit het plan en geen cijfer behalve een kloktijd of de meegegeven getallen
    (`fit/coachkern.mjs:223-227`).
  - Zonder push-sleutels of zonder toestel gebeurt er niets (`fit/coach.mjs:62`, `fit/coach.mjs:94`); een verlopen toestel wordt
    gemarkeerd (`fit/coach.mjs:111`).
  - In het log alleen categorie, dag, standen en aantallen (`fit/coach.mjs:10`, `fit/coach.mjs:118`).
- **Gegevens:** leest `personal_fit.*`, `push_toestel`, `push_dag`, `feature_flag`; schrijft `push_dag`, `push_toestel`.
- **Toets:** `fit/toets.mjs:125`.
- **Zekerheid:** `[gecontroleerd]`; de opbouw van de tekst (`fit/coachkern.mjs:98-350`, `400-475`) is niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('fit-coach', ...)` | `server.mjs:2052` |
| `maakFitCoach`, `tik`, `leesFitZinnen` | `fit/coach.mjs:53`, `fit/coach.mjs:59`, `fit/coach.mjs:29` |
| `fitVenster`, `magFitPush`, `planFitBericht`, `fitPush`, `keurZin`, `kiesZin`, `denylijst` | `fit/coachkern.mjs:72`, `85`, `481`, `359`, `265`, `319`, `170` |
