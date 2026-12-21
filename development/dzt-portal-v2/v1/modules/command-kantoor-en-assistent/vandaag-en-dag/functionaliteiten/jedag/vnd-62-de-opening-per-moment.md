# VND-62 De opening per moment

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit het moment van de dag en de bronnen die er al zijn, maakt de browser het eerste bericht van Chief: een kop, regels, knoppen, een vaste balk met logistieke knoppen, hoeveel voorstellen eronder mogen en een tekst om voor te lezen. Per moment staat er iets anders: ochtend, sport, na het sporten, na de lunch, onderweg, afronden, werkblok, lunch, sales, pauze, training, afsluiten, avond, reis, vrij, meeting, privé en de gewone stand. Het tekenen doet de momentkaart van Command ([CMD-33](../../../command/functionaliteiten/startscherm/cmd-33-de-momentkaart-de-opening-per-moment.md)); het moment zelf komt uit `GET /api/moment` ([VND-22](../je-dag-en-moment/vnd-22-het-moment-en-de-dagsoort.md)).
- **Stand in v1:** aan; code, geen model (`jedag.js:176-183`). `[gecontroleerd]`
- **Wie:** wie het startscherm, Je dag of het scherm-kanaal opent; de bronnen keuren zelf (de routes van `dag/` alleen de eigenaar, `dag/routes.mjs:477`).
- **Schermen:** het startscherm `#vandaag` (`app.js:7564`); de momentkaart `momentKaart` (`app.js:3618-3621`) op Je dag `#dagbeeld` (`app.js:3651`, in de korte vorm, [VND-66](vnd-66-de-korte-opening-op-je-dag.md)) en op het scherm-kanaal `#scherm` (`app.js:4017`, module assistent-en-gesprek).
- **Routes, functie of taak:** `opening` (`jedag.js:363-680`), `meetingRond` (`jedag.js:322-345`), `bijAfspraak` (`jedag.js:346-362`), `bundelMoment` (`jedag.js:794-798`). De bronnen: `m` uit `GET /api/moment`, `o` uit `GET /api/open`, `dag` uit `GET /api/dag`, `reis` uit `GET /api/reis` (privé), `denk` uit `GET /api/denktank`, `fit` uit `GET /api/fit` (privé) en `naarHuis` uit `POST /api/naarhuis` (`jedag.js:176-183`, `jedag.js:363`).
- **Regels:**
  - Een bron die ontbreekt, laat zijn regel weg; nooit een gok (`jedag.js:179`). Zonder `dag` staat er "Weer en verkeer: niet gelezen." (`jedag.js:414`); zonder `reis` "Reisgegevens: niet gelezen." (`jedag.js:595`).
  - Het antwoord: `moment`, `kop`, `regels`, `knoppen`, `balk`, `max`, `echt`, `bij`, `prive`, `voorlees` en soms `kaart` en `rit` (`jedag.js:678-679`).
  - De groet hangt af van het uur in Amsterdam: voor 12:00 Goedemorgen, voor 18:00 Goedemiddag, anders Goedenavond (`jedag.js:184-189`).
  - Een reisdag zonder boeking op die dag wordt de gewone stand (`jedag.js:394-395`).
  - Ochtend: de kop met dag en dagsoort, het weer thuis (en op de bestemming als die niet privé is), dan het dagplan of de eerste afspraak met vertrek (`jedag.js:406-416`). Het dagplan staat in [VND-63](vnd-63-het-dagplan-en-de-regels-op-locatie.md).
  - Sport (`gym`): privé; de sessie uit Fit van vandaag of de volgende, met warming-up en hooguit acht oefeningen; anders een link naar Fit; "Niets zakelijks" (`jedag.js:417-429`).
  - Na het sporten: concepten om door te lezen (hooguit drie), een regel Team en wat stil ligt of opvolging vraagt (`jedag.js:430-440`, `jedag.js:383-393`). Na de lunch komt alleen via de bundel (`jedag.js:441-449`).
  - Onderweg: de klantbriefing (hooguit drie regels) als de afspraak bij de klant past, of de terugweg met naar huis en wat daarna komt; zonder klant de vaste zin "Geen briefing: …"; file vanaf 5 minuten; Navigeer, het kaartje en Volg mijn rit alleen als `/api/dag` dat voor deze afspraak gaf; de QR van de afspraak waar hij heen rijdt en de QR parkeren van de afspraak van net zolang de reservering loopt (`jedag.js:450-482`).
  - Afronden: de afspraak van net met parkeren, deelnemers en QR, waar hij heen gaat, de knoppen Ik vertrek en Gebruik mijn locatie, Notities en Uren; via Eerder vandaag de knop Terug naar nu (`jedag.js:483-500`).
  - Werkblok: de titel en hooguit twee regels uit de zaak van het blok met één actie, anders "Ik houd de rest vast tot …" (`jedag.js:501-511`). Lunch en pauze: hoeveel er urgent is (`jedag.js:512-516`, `jedag.js:525-530`). Sales: hooguit drie deals, dossiers of offerteaanvragen en de knop Opvolgen (`jedag.js:517-524`).
  - Training: de klant en tot hoe laat, parkeren tot, de lijst, de deelnemers, wat ontbreekt met één voorstel om iemand te vragen en wat daarna komt (`jedag.js:531-552`).
  - Afsluiten: hoeveel nog urgent open staat, wat stil ligt, wat vandaag gedaan is, naar huis, "Bevestig je uren van vandaag." en wat morgen eerst komt (`jedag.js:553-564`).
  - Avond: de agenda van morgen, het vertrek, op een vrije dag de reislogistiek, de voorbereiding van elke training of elk bezoek van morgen en een denkvraag (`jedag.js:565-585`).
  - Reis: privé; per boeking van vandaag een regel, het weer op de bestemming en hooguit drie knoppen Instapkaart, Autohuur of Hotel; daarna werk dat weinig energie kost of een denkvraag (`jedag.js:586-602`, `jedag.js:191-192`). Vrij: de reislogistiek van die dag (`jedag.js:603-607`, `jedag.js:378-382`).
  - Meeting: titel en tot hoe laat, wie erbij zit, wie niet reageerde, hooguit drie regels context, een krap vertrek erna, de link Open Teams, Open Meet, Open Zoom of Open call, de QR en Notities (`jedag.js:608-629`, `jedag.js:329`).
  - Privé: "Niets zakelijks; alleen wat echt urgent is." (`jedag.js:630-633`). De gewone stand: de groet met voornaam, de groet zonder groot getal, waar hij nu in zit en het dagplan of de volgende afspraak (`jedag.js:634-641`).
  - Vooraf en na afloop van een meeting staat bovenaan, behalve bij sport, privé, reis en vrij: vanaf 10 minuten vóór een zakelijke afspraak met id "Opnemen of zelf notities?" met twee keuzeknoppen; na afloop, alleen als er gekozen is en tot twee uur erna, Notities en Maak todo's (`jedag.js:322-345`, `jedag.js:643-648`). Geen push vóór een meeting (`jedag.js:323-324`).
  - Eerder vandaag: de afspraak op locatie van eerder blijft één knop weg, behalve bij afronden, training, sport, privé, reis en vrij (`jedag.js:649-652`).
  - Het weekbericht: op maandagochtend of via de bundel `week` drie regels bovenaan (wat deze week bijzonder is, wat stil ligt, een denkvraag) met de kop Je week; een reisdag in de week maakt het privé (`jedag.js:396-399`, `jedag.js:653-665`). Wat stil ligt staat dan niet nog eens los (`jedag.js:385-393`).
  - Hoeveel voorstellen eronder: `MAX` per moment, anders 3 (`jedag.js:185`, `jedag.js:666`). Bij sport, privé, onderweg, afronden, meeting, pauze en training alleen wat echt urgent is (`STRIKT`, `jedag.js:667-669`); `bij` zegt welke zaken van Open bij de afspraak van nu horen (`jedag.js:346-362`, `jedag.js:678`).
  - De vaste balk: onderweg, bij afronden, training, meeting, pauze en reis staan de logistieke knoppen (QR, lijst, map, Navigeer, pas) apart, hooguit vier, met korte labels in een vaste volgorde; Toon lijst wint van Open map (`jedag.js:670-677`).
  - Privé (sport, reis, de logistiek van een vrije dag, een weekbericht met een reisdag) wordt gemeld met `prive`; het voorlezen blijft dan op het toestel (`jedag.js:180-182`, `jedag.js:382`, `jedag.js:418`, `jedag.js:587`, `jedag.js:663`).
  - Een bundel uit een pushmelding opent die dag op zijn moment, maar alleen over de gewone stand, lunch, na het sporten, ochtend, afsluiten of sales (`jedag.js:794-798`; de bundels: [VND-50](../meldingen/vnd-50-de-bundels.md)).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets-moment.mjs:189-305` (de opening per moment), `vandaag/toets-moment.mjs:306-345` (bundels en weekbericht), `vandaag/toets-moment.mjs:922-996` (de meetingkaart, vooraf en na afloop); `vandaag/toets-moment.mjs` draait mee met `vandaag/toets.mjs:1583`.
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `AMS`, `SOORT`, `MAX`, `tijd`, `dagIso`, `dagKort`, `groetVan`, `meer`, `pasHref` | `jedag.js:184-192` |
| `NOTITIES`, `callLabel`, `meetingRond` | `jedag.js:328-345` |
| `bijAfspraak` | `jedag.js:352-362` |
| `opening` | `jedag.js:363-680` |
| `BUNDEL`, `bundelMoment` | `jedag.js:796-798` |
