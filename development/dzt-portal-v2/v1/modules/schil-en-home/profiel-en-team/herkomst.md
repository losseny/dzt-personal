# Profiel en team: herkomst

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De bronnen zijn commentaren in de code en in de migraties en drie secties van `CLAUDE.md`. De plannen waar de code naar verwijst (`plannen/dashboard-per-medewerker-prompt-29okt.md`, `plannen/punten-en-seizoen-3nov.md`, `plannen/aanwezigheid-kantoor-30nov.md`) en de root-`CLAUDE.md` met de grenzen van Wie is waar staan buiten de repo en zijn niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 29 oktober 2026 | Dennie | gezegd | "1 dashboard per medewerker ... en dan het liefst ook een dag programma": Je dag voor iedereen | `team/jedag.mjs:2-3` |
| 29 oktober 2026 | Dennie | gezegd | "mag iets meer dashboard met voortgang achtig, net zoals zij zelf ook de todo's zien": de watchtower als dashboard | `app.js:1460-1461` |
| 29 oktober 2026 | `[onbekend]` | regel | Nieuws en het doel van de week (stap 2); een doel zet hijzelf, zijn begeleider of de eigenaar; afvinken alleen hijzelf | `migraties/1015-nieuws-doel.sql:1-7`, `team/jedag.mjs:14-15` |
| 4 november 2026 | Dennie | besluit | "Begin met B 2. Ik speel mee 3. Zelfde 4. Voor nu wel" en "Moeilijkheid wil ik bij jou neerleggen om te bepalen": punten en seizoen | `migraties/1086-seizoen.sql:1-2` |
| 4 november 2026 | Dennie | gezegd | "learning geeft nu wel echt teveel punten, als iemand alleen maar alle learnings maakt dan wint die de competitie blijkbaar": Learning telt minder | `migraties/1110-seizoen-learning.sql:1-3`, `seizoen/routes.mjs:10` |
| 4 november 2026 | `[onbekend]` (uit het plan) | regel | "hooguit één melding per week naar je eigen toestel, en die zet je zelf aan" | `migraties/1087-seizoen-push.sql:1-2` |
| 4 november 2026 | Dennie | gezegd, besluit | "misschien wel leuk als mensen hun profiel kunnen invullen met een foto etc?" en "Ja, bouw profiel" | `migraties/1115-profiel.sql:1-2`, `profiel/routes.mjs:2`, `CLAUDE.md` (Profiel en Team in het portaal) |
| 4 november 2026 | Dennie | gezegd | "ik kan nieuws niet aanklikken": een bericht klapt open | `portaal/portaal.js:1135` |
| 10 november 2026 | `[onbekend]` | regel | Fase A: de moeilijkheid alleen voor tickets | `seizoen/routes.mjs:75`, `seizoen/routes.mjs:82` |
| 17 november 2026 | Dennie | gezegd | "Duidelijke melding bij nieuwe prio 1 ticket, duidelijke prio lijst ... en agenda. Dus miss een dashboard mode?" | `kantoorscherm/routes.mjs:2-3`, `migraties/1196-kantoorscherm.sql:1-2` |
| 17 november 2026 | Dennie | besluit | "Eigen schermaccount": de rol `kantoorscherm`; geen klantnaam op het scherm | `migraties/1196-kantoorscherm.sql:2`, `kantoorscherm/routes.mjs:3-4` |
| 17 november 2026 | Dennie | gezegd | "op persoonlijke accounts mag de klantnaam er wel bij" | `kantoorscherm/routes.mjs:39` |
| 17 november 2026 | Dennie | gezegd | "ik wil gewoon dat iedereen zo'n dashboard krijgt" | `kantoorscherm/routes.mjs:58` |
| 17 november 2026 | Dennie | gezegd | "gewoon rechtsbovenin dashboard view ... dat hij in één keer ziet wanneer er iets aan de hand is" | `dzt-schil.js:983` |
| 19 november 2026 | Dennie | waarneming | Wat een mens op je naam zet moet opvallen tussen het automatische: het label monitoring en Te doen op het dagplan | `team/jedag.mjs:56-57` |
| 19 november 2026 | Dennie | gezegd | "die mag je van mij bouwen (...) maar dan moet dat even onder feedback komen. En dus in één dashboard.": de check-in, met 5 punten | `migraties/1223-checkin.sql:1-7` |
| 19 november 2026 | Dennie | besluit | "Ja, volgens advies" (K3): het werk van het team staat in Service; op `#team` in Command alleen de weg naar de pagina per persoon | `app.js:1504-1505` |
| 24 november 2026 | Dennie | gezegd | "wel handig trouwens om de reistijd (gemeten, live met maps) in het dashboard te hebben" | `kantoorscherm/routes.mjs:14` |
| 30 november 2026 | Dennie | gezegd | "Zolang die niet in zijn agenda heeft aangegeven dat hij thuis werkt of vrij is of buiten de deur een project hebt, zou hij op kantoor moeten zijn." | `kantoorscherm/aanwezig.mjs:2-3` |
| 30 november 2026 | Claude | regel | De werktijden koos Claude; weg gaat voor de werklocatie uit Google | `kantoorscherm/aanwezig.mjs:10`, `kantoorscherm/aanwezig.mjs:14` |
| 30 november 2026 | Dennie | gezegd, besluit | "Je kan natuurlijk ook een aanwezigheids switch ofzo in de portal maken" en op het voorstel "Ja en een aanwezigheids board op portal.dztechnologies.dev/board" | `migraties/1327-aanwezig-zelf.sql:1-2` |
| 30 november 2026 | Dennie | besluit | "verwijder buddy maar, dat gebruikt toch niemand": het maatje op het dashboard is weg | `kantoorscherm/routes.mjs:13`, `CLAUDE.md` (Het maatje is weg, agenda koppelen op Instellingen) |
| 1 december 2026 | Dennie | gezegd | "ik wil dat alle voorstellen ook uit command gaan ... zo simpel mogelijk": schermen van Command openen op het portaal | `app.js:112-113` |
| 2 december 2026 | Dennie | gezegd | "heel veel losse tapjes ... kunnen we zaken samenvoegen? ... misschien met een home per sectie": Profiel onder de avatar | `dzt-schil.js:685-686` |
| 8 december 2026 | `[onbekend]` (feedback 38) | gevraagd | Waar je bent zet je ook op de pagina Team | `portaal/portaal.js:1446` |
| 14 december 2026 | Dennie | besluit | "1 en 2 samen": zonder gekoppelde agenda op een werkdag op kantoor | `kantoorscherm/aanwezig.mjs:46`, `portaal/portaal.js:1216` |
| 14 december 2026 | Dennie | gezegd | "vervang het icoontje van het ipad dashboard ... voor deze versie": het icoon opent `/tekst` | `dzt-schil.js:1007-1008` |
| 15 december 2026 | Dennie | gezegd | "simpele kaarten met een foto en misschien erop het doende van vandaag, locatie en of hij aan het werk is of niet. En als hij niet aan het werk is, dan is hij gewoon grayed out" en "Ja, het hele team mag elkaar zien" | `wieiswaar/routes.mjs:3-4`, `migraties/1480-wie-is-waar.sql:1-2` |
| 15 december 2026 | Dennie | regel | Bezet: een privé-afspraak in werktijd geeft alleen Bezet met het tijdvak | `wieiswaar/routes.mjs:12-13` |
| 19 december 2026 | Dennie | gezegd | "wil je command migreren naar portal": `app.dztechnologies.dev` stuurt door naar het portaal | `app.js:116`, `app.js:123` |
