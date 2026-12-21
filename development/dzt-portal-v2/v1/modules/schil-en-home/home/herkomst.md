# Home: herkomst

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De bron is vrijwel steeds een commentaar in de code. `CLAUDE.md` heeft geen eigen sectie over Home; wel over het dashboard per onderdeel en over het portaal offline. De plannen in `plannen/` waar het commentaar naar verwijst staan niet in de repo. Citaten zijn overgenomen zoals ze in de bron staan; `...` staat waar de bron of deze tabel inkort.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 4 november 2026 | Dennie | gezegd | "met z'n allen er al in gaan werken": het portaal als één adres met Home, Uren, Service, Projecten en Learning | `server.mjs:259-261` |
| 4 november 2026 | Dennie | gezegd | "... in plaats van allemaal aparte URL's": de Home met per module een tegel | `portaal/portaal.js:1-2` |
| 4 november 2026 | Dennie | gezegd | "waar is de FM vibe gebleven": dezelfde opbouw als Je dag in Command | `portaal/portaal.js:55-56` |
| 4 november 2026 | Dennie | gezegd | "het home dashboard mag echt wel wat uitgebreider, echt een dag overview": Je dag als tijdlijn | `portaal/portaal.js:332` |
| 4 november 2026 | Dennie | gezegd | "ik kan nieuws niet aanklikken" | `portaal/portaal.js:1135` |
| 4 november 2026 | Dennie | gezegd | "de ticket vanaf home al kan aanpassen, zoals doorzetten, sluiten etc zonder helemaal naar die module te moeten" | `portaal/portaal.js:1151-1152` |
| 4 november 2026 | Dennie | gezegd | "misschien wel leuk als mensen hun profiel kunnen invullen met een foto etc?" | `portaal/portaal.js:1196` |
| 5 november 2026 | Dennie | gezegd, besluit | "dashboard geeft voor mij niet de juiste taken ..." en "Ja allebei": voor de eigenaar ook Open uit Command en de projecten zonder leider (klantnamen in het citaat niet overgenomen) | `portaal/portaal.js:263-264` |
| 5 november 2026 | Dennie | gezegd | "klik hier op doorgaan en ik kom bij alle projecten": een taak opent zelf | `portaal/portaal.js:292` |
| 5 november 2026 | Dennie | gezegd | "heel veel ruis ... tickets of taken waar ik niks aan kan aanpassen": alleen wat je nu kunt doen | `portaal/portaal.js:295` |
| 5 november 2026 | Dennie | gezegd | "2 idd en dat je hem aan een project kan hangen wanneer je dat wilt": Mijn todo's | `portaal/portaal.js:970` |
| 5 november 2026 | Dennie | gezegd | "deze wijzen nog naar command": een zaak als blad in het portaal | `portaal/portaal.js:1020` |
| 12 november 2026 | `[onbekend]` | regel | Sales bestaat op het portaal alleen voor de eigenaar, via een eigen lijst en een slot dat standaard dicht is | `server.mjs:262-265` |
| 13 november 2026 | Dennie | gezegd | "klaarzetten in mijn portal onder feedback"; "mijn gedachten erin zetten, zetten op uitvoeren en dat jij het dan uitvoert" | `portaal/portaal.js:1500`, `portaal/portaal.js:1636` |
| 17 november 2026 | Dennie | besluit | "Beide doen. Maar niet alleen uren, alles offline": het portaal offline, twee schakelaars die uit beginnen | `migraties/1194-portaal-offline.sql:1-4`; `CLAUDE.md` (Het portaal offline, fase 2) |
| 19 november 2026 | Dennie | besluit | "Ja, volgens advies": Home is het ene startscherm van de eigenaar, met de blokken uit Je dag | `portaal/portaal.js:63-66` |
| 19 november 2026 | Dennie | gezegd | "er zou een belletje moeten zijn gegaan ... of het moet bij hun in de vandaag zijn gekomen": Nieuw op je naam | `portaal/portaal.js:402` |
| 19 november 2026 | Dennie | gevraagd | "zet maar een doorloop menu klaar daarvoor in de notifications": Care-klant maken | `portaal/portaal.js:1508` |
| 20 november 2026 | `[onbekend]` | gevraagd | "zorg ervoor dat Home wat sneller is": alles in één ronde laden | `portaal/portaal.js:250` |
| 21 november 2026 | Dennie | gevraagd | "maak t ook even makkelijker om notificaties aan te zetten op de iphone" | `portaal/portaal.js:1204` |
| 24 november 2026 | Dennie | besluit | "ok voer maar door": de rustige Home; Lopende zaken niet meer als blok | `portaal/portaal.js:68-70` |
| 24 november 2026 | Dennie | gezegd | "vandaag te doen 22 stuks, ik zou niet weten waar ik moet beginnen": de eerste vijf | `portaal/portaal.js:413` |
| 24 november 2026 | Dennie | gezegd | "ik zie bij klaargezet maar waarom niet gewoon in je dag" | `portaal/portaal.js:146` |
| 25 november 2026 | Dennie | gezegd | "mooi als home zich 1x per 5 min refreshed" | `portaal/portaal.js:2820` |
| 26 november 2026 | Dennie | gevraagd | "maak even 1 settings page in portal waar alles wat je kan instellen samen komt" | `portaal/portaal.js:1857` |
| 30 november 2026 | Dennie | besluit | "maak maar als nieuwe skin eroverheen maar wel met de optie om te schakelen tussen de skins, nieuw en oud": eerst alleen de eigenaar | `portaal/portaal.js:472-474` |
| 30 november 2026 | Dennie | gezegd | "kleur kaart urgentie / type taak ... of miss urgentie met aantal sterren"; hij koos de balk met wachtdagen | `portaal/portaal.js:351-352` |
| 30 november 2026 | Dennie | gevraagd | Kies je dashboard: "... dat mensen via het portaal kunnen kiezen welk interface ze het mooiste vinden ... meerdere keuzes"; op de vraag waar: "In het portaal" | `migraties/1326-dashboardkeuze.sql:1-3`, `kantoor/dashboardkeuze.mjs:2-3` |
| 30 november 2026 | Dennie | gezegd | "een aanwezigheids switch ... in de portal" | `portaal/portaal.js:1211` |
| 1 december 2026 | Dennie | gezegd | "Het vandaag te doen weg halen mag wat smoother. Misschien gewoon verwerken in de interface en daarna gebundeld op de achtergrond verwerken?" | `portaal/portaal.js:1044-1045` |
| 1 december 2026 | Dennie | gezegd | "ik wil dat alle voorstellen ook uit command gaan. En in de portal"; "Ik zie nog steeds open in command" | `portaal/portaal.js:1947`, `portaal/portaal.js:1054` |
| 1 december 2026 | Dennie | besluit | "Ja bouw": blinde vlekken op Home (werk zonder eigenaar, stille inkoop) | `portaal/portaal.js:108` |
| 2 december 2026 | Dennie | gezegd | "heel veel losse tapjes ... misschien met een home per sectie ofzo?" | `portaal/portaal.js:2424`, `dzt-schil.js:685` |
| 2 december 2026 | Dennie | besluit | "Jij alles, team eigen projecten": Projecten die aandacht vragen | `portaal/portaal.js:196-197` |
| 4 december 2026 | Dennie | gezegd | "als ik op werk klik, dat je een werk dashboard krijgt waar alles samenkomt ... met grafieken ..." met de knoppen als "living tiles" en "hou het rustig en overzichtelijk" | `sectie/sectie.mjs:2-3`; `CLAUDE.md` (Dashboard per onderdeel) |
| 4 december 2026 | Dennie | gezegd | "op de home wil ik makkelijk een ticket kunnen maken voor projecten maar ook intern om op te pakken" | `portaal/portaal.js:477` |
| 4 december 2026 | Dennie | gezegd | "als ik er op klik kom ik in een grote lijst, terwijl uitklappen en vragen of helpen slimmer is" | `portaal/portaal.js:72-73` |
| 13 december 2026 | Losseny; Dennie | gezegd; besluit | "zichtbaar wie die week verantwoordelijk is"; "volgens advies": de supportdienst op Home en Team | `portaal/portaal.js:224` |
| 14 december 2026 | Dennie | gezegd | "waarom is mijn home pagina zo druk" en "eens met jouw suggesties": oude voorstellen als één regel; Ter info en Je wacht op niet in Vandaag te doen | `portaal/portaal.js:167-168`, `portaal/portaal.js:277` |
| 15 december 2026 | Dennie | besluit | "ok doe maar, maar subtiel": de knop Volgende en het eerstvolgende project | `volgende/volgende.mjs:2`, `portaal/portaal.js:232` |
| 16 december 2026 | `[onbekend]` | regel | De persoonlijke Home alleen voor het account van de eigenaar, standaard uit, direct in te trekken | `server.mjs:670-671`, `scripts/uren.mjs:43` |
| 18 december 2026 | Edwin (feedback 43) | waarneming | `cc.eigenaar` hebben ook admins; de eigenaarsblokken alleen voor de echte eigenaar; Nieuw alleen als het nog open op jouw naam staat | `portaal/portaal.js:251`, `portaal/portaal.js:380` |
| 19 december 2026 | Dennie | gezegd | "laat dingen niet staan": wat alleen op `/command` stond, staat in het menu van het portaal | `dzt-schil.js:688`; `CLAUDE.md` (Command naar het portaal) |
| 20 december 2026 | Dennie | gezegd | "1 maar alles van command moet naar de portal": Offertes en Kansen lezen | `portaal/portaal.js:2548`, `server.mjs:310` |
