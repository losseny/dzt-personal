# VND-50 De bundels: ochtend, na de lunch en afsluiten

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie pushmeldingen per dag naar de eigen toestellen van de eigenaar, op het moment uit de agenda: na het sporten of vanaf 08:00, na de lunch en bij het afsluiten. Op het vergrendelscherm alleen aantallen. Een tik opent het startscherm op het moment van de bundel.
- **Stand in v1:** achter de flags `cc.push.bundel-ochtend`, `cc.push.bundel-middag` en `cc.push.bundel-afsluiten`; beginwaarde aan als één van vijf oude meldingen aan stond (`migraties/511-bundels.sql:18-27`). Zonder VAPID-sleutel uit (`meldingen/bundel.mjs:175`).
- **Wie:** alleen naar de toestellen van de eigenaar (`meldingen/bundel.mjs:6`, `meldingen/bundel.mjs:100`).
- **Schermen:** de pushmelding; de tik opent `#vandaag?bundel=…&dag=…` (`meldingen/bundel.mjs:228`).
- **Routes, functie of taak:** de taak `bundel`, soort regel, elke `5 * 60e3` ms (`server.mjs:2093-2099`); `bundelRonde` (`meldingen/bundel.mjs:174`), `bundelKern` (`meldingen/bundel.mjs:186`), `bundelVan` (`meldingen/bundel.mjs:39`), `bundelTekst` (`meldingen/bundel.mjs:58`). De schakelaars zet de eigenaar op de server met `npm run meldingen -- aan|uit bundel-ochtend|bundel-middag|bundel-afsluiten` (`package.json:82`, `scripts/meldingen.mjs:3-5`, `scripts/meldingen.mjs:16`, `scripts/meldingen.mjs:29`); de stand lezen: VND-59.
- **Regels:**
  - Het script werkt de rij in `feature_flag` bij met de rol `eigenaar` en meldt daarna dat de sleutel aan of uit staat; of er een rij is bijgewerkt, controleert het niet (`scripts/meldingen.mjs:25`, `scripts/meldingen.mjs:29-30`). Uit is pauze: de bundelronde leest de schakelaar vlak vóór elke verzending, een herstart is niet nodig (`scripts/meldingen.mjs:10`).
  - Alleen op een kantoor- of klantdag en als de agenda gelezen is (`meldingen/bundel.mjs:40`).
  - Ochtend: moment nasport, of de gewone stand buiten een afspraak tussen 08:00 en 10:30; middag: 13:00-15:30 zonder afspraak, lunch-item of blok; afsluiten: moment afsluiten (`meldingen/bundel.mjs:39-47`).
  - Eén per soort per dag (`push_dag`); een gemiste bundel komt niet later (`meldingen/bundel.mjs:11`, `meldingen/bundel.mjs:203-204`).
  - Inhoud: aantallen uit Open (urgent, concepten, stille zaken, offertedossiers, facturen), de dagen zonder werkblok door ontbrekende reistijd en de begintijd van de eerste afspraak; nooit een naam, onderwerp of titel; hooguit 120 tekens; niets te melden = geen melding (`meldingen/bundel.mjs:53-80`, `meldingen/bundel.mjs:210-213`).
  - Niet alles gelezen staat erbij (`meldingen/bundel.mjs:73`, `meldingen/bundel.mjs:76`).
  - Eerst vastleggen als `bezig`, dan de schakelaar en de stille uren nog eens lezen, dan sturen (`meldingen/bundel.mjs:215-229`).
  - Een verlopen toestel wordt gemarkeerd; `laatst_ok` bij aangenomen (`meldingen/bundel.mjs:107-108`).
  - Wat in de bundel zat, komt niet ook nog los als urgent (`meldingen/bundel.mjs:230`).
- **Gegevens:** `push_dag`, `push_urgent`, `push_toestel`, `mail_planblok_dag`, `mail_actie_beleid`, `feature_flag`.
- **Toets:** `meldingen/toets.mjs:1-411`.
- **Zekerheid:** `[gecontroleerd]`; de stand van de flags in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VLAG`, `bundelVan`, `bundelTekst` | `meldingen/bundel.mjs:27-80` |
| `bundelRonde`, `bundelKern`, `verstuurNaar` | `meldingen/bundel.mjs:101-235` |
| De taak `bundel` | `server.mjs:2093` |
| De schakelaars zetten (script) | `scripts/meldingen.mjs:16-31` |
