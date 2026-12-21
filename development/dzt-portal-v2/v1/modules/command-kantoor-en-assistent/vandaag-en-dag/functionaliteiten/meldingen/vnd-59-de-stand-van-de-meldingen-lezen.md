# VND-59 De stand van de meldingen lezen met een script

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdracht op de server die in één keer laat zien hoe de pushmeldingen ervoor staan: of de VAPID-sleutel er is, hoeveel toestellen aangemeld zijn, welke schakelaars aan of uit staan en wat er vandaag is verstuurd of gemeten. Hetzelfde script zet de schakelaars (zie VND-50 tot en met VND-53); na elke wijziging toont het deze stand.
- **Stand in v1:** aan, alleen vanaf de opdrachtregel (`package.json:82`, `scripts/meldingen.mjs:1-9`).
- **Wie:** wie op de server een npm-script kan draaien. Het script opent de database met de rol `eigenaar` (`scripts/meldingen.mjs:25`); zonder `UREN_PG_EIGENAAR` verbindt `openDb` als `dzt_uren_eigenaar` met de database `dzt_uren` op `127.0.0.1:5432` (`db.mjs:16-26`).
- **Schermen:** geen scherm. Het vak "Meldingen op dit toestel" (`pushVak`, `app.js:4285-4286`) noemt het script als de plek om per soort te pauzeren (`app.js:4307`); de uitvoer van het script verwijst voor het aanmelden van een toestel naar Mail, Instellingen (`scripts/meldingen.mjs:43`). Bij welke module `pushVak` hoort, is hier niet vastgesteld `[onbekend]`.
- **Routes, functie of taak:** `npm run meldingen` of `npm run meldingen -- stand` (`package.json:82`, `scripts/meldingen.mjs:2`, `scripts/meldingen.mjs:19`); de functie `toonStand` (`scripts/meldingen.mjs:35-47`).
- **Regels:**
  - Zonder opdracht geldt `stand` (`scripts/meldingen.mjs:19`).
  - Een onbekende opdracht of soort geeft de gebruiksregel en eindigt met code 1 (`scripts/meldingen.mjs:21-24`). Geldige soorten zijn de sleutels van `VLAGGEN`: `bundel-ochtend`, `bundel-middag`, `bundel-afsluiten`, `week`, `urgent`, `fit-ochtend`, `fit-avond` (`scripts/meldingen.mjs:16-17`); voor de vertrekmelding `vertrek aan|schaduw|uit` (`scripts/meldingen.mjs:20`).
  - De VAPID-sleutel: alleen of hij aanwezig is, nooit de waarde; ontbreekt hij, dan verwijst de uitvoer naar `npm run mail -- push` (`scripts/meldingen.mjs:43`). `leesGeheim('vapid')` leest het geheim `uren-vapid` (`geheimen.mjs:17-18`).
  - Toestellen: het aantal rijen in `push_toestel` zonder `verlopen` (`scripts/meldingen.mjs:38`).
  - Schakelaars: per soort `AAN` of `uit` uit `feature_flag`; de vertrekmelding als `AAN`, `SCHADUW (meet, stuurt niet)` of `uit` uit de twee sleutels `cc.push.vertrek` en `cc.push.vertrek-meten` (`scripts/meldingen.mjs:36-37`, `scripts/meldingen.mjs:44-45`).
  - Vandaag (Amsterdamse datum): alle rijen van `push_dag` met soort, stand en aantal toestellen, zonder filter op soort of eigenaar; het aantal urgente meldingen als het aantal verschillende tijdstippen `op` in `push_urgent` met een andere stand dan `gezien`, `bundel` of `nacht`; de vertrekmelding als aantal per stand uit `push_vertrek` (`scripts/meldingen.mjs:39-42`, `scripts/meldingen.mjs:46`).
  - Na `aan`, `uit` of `vertrek` toont het script ook de stand, behalve als `vertrek aan` weigert (`scripts/meldingen.mjs:27-32`, `scripts/meldingen.mjs:56`).
  - De Fit-coach (`fit-ochtend`, `fit-avond`) staat in hetzelfde script en hoort bij de module prive (`scripts/meldingen.mjs:8`, `scripts/meldingen.mjs:17`).
- **Gegevens:** leest `feature_flag`, `push_toestel`, `push_dag`, `push_urgent`, `push_vertrek`; leest de geheimenopslag (`uren-vapid`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; of het script in productie zo wordt gebruikt, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VLAGGEN`, `VERTREK`, de keuze van de opdracht | `scripts/meldingen.mjs:16-24` |
| `toonStand` | `scripts/meldingen.mjs:35-47` |
| De npm-opdracht | `package.json:82` |
