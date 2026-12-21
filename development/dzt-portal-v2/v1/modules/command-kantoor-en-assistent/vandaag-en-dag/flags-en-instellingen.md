# Vandaag en dag: flags en instellingen

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `dag.denktank` | De denktank zoekt een denkvraag | `true` | `migraties/901-denktank.sql:16-17`, `dag/denktank.mjs:196`, `dag/denktank-cli.mjs:10` |
| `cc.push.bundel-ochtend` | Bundel 1 | aan als een van vijf oude pushflags aan stond | `migraties/511-bundels.sql:18-22`, `meldingen/bundel.mjs:27` |
| `cc.push.bundel-middag` | Bundel 2 | idem | `migraties/511-bundels.sql:23` |
| `cc.push.bundel-afsluiten` | Bundel 3 | idem | `migraties/511-bundels.sql:24` |
| `cc.push.week` | Het weekbericht op maandag | idem | `migraties/511-bundels.sql:25` |
| `cc.push.urgent` | Urgent tussendoor | idem | `migraties/511-bundels.sql:26` |
| `cc.push.vertrek` | De vertrekmelding sturen | `false` | `migraties/513-push-vertrek.sql:24` |
| `cc.push.vertrek-meten` | De vertrekmelding meten zonder te sturen (schaduw) | `true` | `migraties/513-push-vertrek.sql:25` |
| `mail.weging` | De kern per mail op Open (module mail) | `false` volgens [inventaris/vlaggen.md](../../../inventaris/vlaggen.md), regel 82 | `server.mjs:619` |
| `werk.schrijver` | Doorzetten maakt een ticket in DZT Service in plaats van Linear (module werk) | `false` volgens [inventaris/vlaggen.md](../../../inventaris/vlaggen.md), regel 141 | `werk/spiegel.mjs:22`, `vandaag/doorzet.mjs:99` |
| `cc.opvolgen` | Deals op Open (module kansen) | `false` volgens [inventaris/vlaggen.md](../../../inventaris/vlaggen.md), regel 27 | `opvolgen/routes.mjs:17`, `server.mjs:625` |

De zeven pushsleutels hierboven zet de eigenaar op de server met `npm run meldingen` (`scripts/meldingen.mjs:16-18`, `scripts/meldingen.mjs:29`, `scripts/meldingen.mjs:58-59`; VND-50 tot en met VND-53). Hetzelfde script zet ook `cc.push.fit-ochtend` en `cc.push.fit-avond` van de Fit-coach (module prive; beginwaarde `false`, `migraties/503-fit-coach.sql:8-9`, `scripts/meldingen.mjs:17`). `cc.push.opvolging` staat niet in het script (`scripts/meldingen.mjs:16-17`).

De migratie 511 zet bij de oude losse pushflags (`cc.push.dagbriefing`, `cc.push.vraag`, `cc.push.stil`, `cc.push.opvolging`, `kantoor.push.offerte`) een toelichting dat de server ze niet meer stuurt (`migraties/511-bundels.sql:28-29`).

## Vaste grenzen in de code

| Wat | Waarde | Vindplaats |
|---|---|---|
| Bewaartijd van Open | 150 s | `vandaag/open.mjs:21` |
| Kern per dag | 40; geheugen hooguit 500; pauze na een fout 30 min | `vandaag/open.mjs:638`, `vandaag/open.mjs:660`, `vandaag/open.mjs:665` |
| Tickets stil; rust laat, herinnerd, toegewezen | 7 dagen; 30, 7, 7 dagen | `vandaag/open.mjs:436` |
| Je wacht op op Open | vanaf 5 werkdagen | `vandaag/open.mjs:226` |
| Oud; deadline verstreken | 5 werkdagen; 14 dagen | `vandaag/open.mjs:194` |
| Herhaalmail | minstens 4 woorden | `vandaag/open.mjs:175-177` |
| Rust tot | hooguit 366 dagen; opruimen na 30 dagen | `vandaag/open.mjs:728`, `vandaag/open.mjs:732` |
| Todo's | 2 min vers, tot 10 min oud terug, 10 pagina's van 100 | `vandaag/todo.mjs:22`, `vandaag/todo.mjs:61` |
| Je dag | Let op 4, Misschien vergeten 6, wachten vanaf 3 werkdagen, overlap 5 min, krap 60 min | `vandaag/dag.mjs:20-25` |
| Privé vanaf; avond | 18:00; 19:00 | `vandaag/moment.mjs:114`, `dag/kern.mjs:129` |
| Bewaartijd per bron in `dag/` | agenda 1 min, klanten 5, weer 30, verkeer 10 (ver weg 30), tickets 5, briefing 5, reis 5, denktank 1, voorbereiding 10, werkblok 2 | `dag/routes.mjs:52-54` |
| Google Routes | 200 per dag, 10 achter de hand; live 55 s | `dag/routes.mjs:58-62` |
| Vertrek | marge 10 min, vorige afspraak 4 uur, reisblok 60 min, file vanaf 5 min, weer 07:00-20:00, uiterlijk 15 min | `dag/kern.mjs:15` |
| Vertrekmelding | 06:00-22:00, plan 3 uur, live 20 min, druk 10 min, vooraf 15 min | `dag/kern.mjs:183` |
| Urgent | 5 per dag | `meldingen/bundel.mjs:29` |
| Overzicht | deadlines 7 dagen, oud 14, jij 7, hen 14, zaken hooguit 60 | `vandaag/overzicht.mjs:16`, `vandaag/overzicht.mjs:182`, `dag/routes.mjs:933` |
| Dashboard | top 10, oude mail na 10 werkdagen | `vandaag/dashboard.mjs:9` |
| Deelnemers | hooguit 40 | `dag/lijst.mjs:19` |
| Denktank | open 7, rust 28, klaar 365, week 6 dagen, verzoek vanaf 20 uur, 1500 tekens | `dag/denktank.mjs:22` |
| Meeting-voorbereiding | 06:00-17:00 | `server.mjs:2318-2319` |
| Voorstellen per moment (`jedag.js`) | `MAX` per moment, anders 3 | `jedag.js:185`, `jedag.js:666` |
| Misschien vergeten (`jedag.js`) | 3 in beeld, de rest onder "en N meer" | `jedag.js:52-53` |
| Verversen onderweg (`jedag.js`) | rit 1 of 2 minuten; afstand 1 minuut; naar huis 1 of 5 minuten; 5 s speling | `jedag.js:787-792` |
| Marge voor parkeren en aanmelden (`jedag.js`) | 15 minuten als de server geen marge geeft | `jedag.js:261` |
| Krap of botst (`jedag.js`) | minder dan 15 minuten | `jedag.js:262-263` |
| Meeting vooraf en na afloop (`jedag.js`) | 10 minuten vooraf; tot 2 uur na afloop | `jedag.js:332`, `jedag.js:338` |
| File tonen (`jedag.js`) | vanaf 5 minuten (vertrek, onderweg), vanaf 3 minuten (naar huis) | `jedag.js:208`, `jedag.js:244`, `jedag.js:467` |
| Let-op in de autostand (`jedag.js`) | receptiezin hooguit 34 tekens; hooguit twee delen | `jedag.js:755`, `jedag.js:770` |
| Vaste balk (`jedag.js`) | hooguit vier knoppen | `jedag.js:673-676` |
| Herkennen van spraak (`jedag.js`) | exact vanaf 3 tekens; afstand 1 vanaf 8 (één woord) of 6 (twee tot vier woorden) | `jedag.js:827`, `jedag.js:834` |

## Instellingen en omgeving

- `DZT_KLAARGEZET`: de map met PDF's, met een vaste terugval (`klaargezet.mjs:12`).
- De instelling `bedrijf` (adres): het kantoor als bestemming (`dag/routes.mjs:387`, `dag/routes.mjs:488`, `dag/routes.mjs:1062`).
- Het vertrekadres via `GET /api/mijnvertrekadres` (module ritten) (`dag/routes.mjs:386`, `dag/routes.mjs:1088`).
- De Routes-sleutel `uren-routes-api` (alleen de naam; `dag/routes.mjs:12`).
- De VAPID-sleutel `uren-vapid` (alleen de naam): `npm run meldingen -- stand` toont alleen of hij er is (`scripts/meldingen.mjs:43`, `geheimen.mjs:17-18`).
- `UREN_PG_EIGENAAR`: de verbinding van het script `scripts/meldingen.mjs` met de rol `eigenaar`; zonder deze variabele `dzt_uren` op `127.0.0.1:5432` (`scripts/meldingen.mjs:25`, `db.mjs:17-26`).

## Op het toestel

- `localStorage` `dzt-tekst-filter` en `dzt-tekst-oprio` op `/tekst` (`vandaag/tekst.js:13-14`).
- De IndexedDB-kopie van `/api/open`; niet in de kopie: `/api/open?vers`, `/api/moment`, `/api/dag`, `/api/dagtitels`, `/api/routesteller`, `/api/reis` en `/api/reisbijlage` (`app.js:7646`, `app.js:6976-6977`, `app.js:7043`, `app.js:5090`).
