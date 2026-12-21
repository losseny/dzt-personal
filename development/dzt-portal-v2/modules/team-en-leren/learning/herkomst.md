# Learning: herkomst

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De bronnen zijn commentaren in de code en de migraties. De plannen in `plannen/` waar de code naar verwijst (onder meer `plannen/learning-dzt-26okt.md` en `plannen/portaal-per-rol-27okt.md`) staan buiten de repo en zijn niet gelezen. Namen van stagiairs in de citaten zijn weggelaten.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 26 oktober 2026 | Dennie | besluit | "Begin maar met de stagiair. We werken met Milestone. We hebben 2 type stagiairs, dev en IT." Een eigen schema `learning`, los van Groei | `migraties/961-learning.sql:2-6` |
| 26 oktober 2026 | Dennie | besluit | De eigenaar ziet alles behalve de reflectie-antwoorden: "vrij oefenen moet veilig zijn" | `migraties/961-learning.sql:3` |
| 26 oktober 2026 | Dennie | gevraagd | Week 0 en de onboarding: "onboarding, dus alle accounts goed zetten, uitleggen hoe de systemen werken (of gewoon via een onboarding programma met plaatjes) maar ook intern onboarding klaarzetten voor iemand." | `learning/welkom.mjs:2-4` |
| 26 oktober 2026 | niet genoemd | waarneming | Het model verzon diepe URL's die 404 gaven; daarom een derde poging zonder internet met vaste Milestone-bronnen | `learning/stof.mjs:215-216`, `learning/route.mjs:37-40` |
| 27 oktober 2026 | Dennie | besluit | Een derde route Dev Tech Lead: "moeilijker en meer op techlead niveau. Uitdagen." | `migraties/984-learning-lead.sql:1-2` |
| 27 oktober 2026 | Dennie | gevraagd | Een route vanaf de basis: "Kan je een stap terug naar IT basis netwerk en windows kennis opwerkend omhoog?" | `migraties/1002-learning-basis.sql:2-3` |
| 27 oktober 2026 | Dennie | besluit | "Stagiair mét uren" en "iedereen moet gewoon uren invullen"; ook "Uren van stagiairs keurt de stagebegeleider goed, maar moet makkelijk aangepast kunnen worden naar mij" | `migraties/991-stagiair-uren.sql:2-3` |
| 27 oktober 2026 | Dennie | besluit | Een lerende is geen stagiair: alleen met `stage = true` keurt de begeleider de uren | `migraties/994-stage-vlag.sql:1-3` |
| 27 oktober 2026 | Dennie | gevraagd | Dagplan: "voor de stagiair per dag opdrachten en als het niet af is komt het de volgende dag terug. Die gekoppeld aan harvest maar wel ook tijd voor dingen die dzt verder helpen zoals support" | `learning/dagplan.mjs:2-3`, `migraties/995-dagplan.sql:2-3` |
| 27 oktober 2026 | Dennie | besluit | Herinnering via push ("Keuze Dennie (27 okt): push") | `learning/push.mjs:2` |
| 27 oktober 2026 | Dennie | gevraagd | Losse opdrachten: de vragen als eerste opdracht in Learning en "laat mij dan de resultaten zien van wat ze hebben gedaan" | `migraties/993-learning-extra.sql:1-2`, `learning/routes.mjs:339` |
| 27 oktober 2026 | Dennie | gevraagd | AI-controle: "die vragen die ze maken, laat ai dat dan ook checken of t klopt" | `migraties/999-learning-extra-controle.sql:1`, `learning/extra.mjs:222` |
| 27 oktober 2026 | Dennie | gevraagd | Vijf vragen: "wel leuk om bij elk leerblok even 5 vragen te maken die ze moeten antwoorden" | `migraties/1001-learning-vragen.sql:1-2`, `learning/stof.mjs:88-89` |
| 27 oktober 2026 | Dennie | gevraagd | "links naar filmpjes om te kijken over het onderwerp" | `learning/stof.mjs:240` |
| 27 oktober 2026 | Dennie | gevraagd | "maak t echt een journey" (de reis) en "Meer plaatjes in de opdrachten" | `learning/route.mjs:676`, `learning/route.mjs:654` |
| 27 oktober 2026 | Dennie | gevraagd | Meekijken: "kijken hoe het portaal eruit ziet voor iedereen ... als ik op de naam klik" | `learning/routes.mjs:286` |
| 27 oktober 2026 | Dennie | gevraagd | De CEO-route in Learning: "dat mag allemaal hier in en linken naar mijn command dashboard zodat ik niet op 2 routes een leerpath heb"; ook "Ja boeken etc in ceo route voor mij" | `learning/ceo.mjs:2`, `learning/ceo.mjs:32` |
| 27 oktober 2026 | Dennie | gevraagd | "maak duidelijk hoe het werkt door een instructie bij de eerste keer inloggen"; "maak de interface op groot scherm even gewoon groot en mooi"; de reflectie "mag wat mooier worden weggewerkt" | `learning.js:298`, `learning.js:266`, `learning.js:122` |
| 28 oktober 2026 | Dennie | gevraagd | De kennisbank: "een soort milestone troubleshooting guide ... zodat stagiairs en medewerkers een kennis database hebben als ze willen troubleshooten"; gekozen: Notion leidend, zoeken plus een stappenplan | `learning/kennis.mjs:2-4`, `migraties/1008-kennisbank.sql:1-3` |
| 28 oktober 2026 | Dennie | besluit | Vraag de kennisbank: "en ja bouw maar idd" | `migraties/1009-kennisbank-vraag.sql:1` |
| 28 oktober 2026 | Dennie | gezegd | "Terug werkt niet goed" | `learning.js:209` |
| 29 oktober 2026 | Dennie | gevraagd | Aanpassen: "kan je in learning een adjust button maken dat hij daar een file of tekst kan uploaden en dat AI het verder oppakt?"; zijn keuzes: iedereen, direct wegschrijven, Geverifieerd alleen met "getest in het veld" | `learning/kennis-aanpassen.mjs:2-4` |
| 29 oktober 2026 | Dennie | gevraagd | Foto's en screenshots in de procedure; daarna "Ja" | `learning/kennis-aanpassen.mjs:5`, `migraties/1011-kennis-beeld.sql:1-2` |
| 29 oktober 2026 | Dennie | gezegd | "per portaal of functie mag je best een ? in de hoek doen" en "daar mogen ook alle tutorials van de systemen" | `learning.js:322`, `learning.js:1057` |
| 30 oktober 2026 | Dennie | gevraagd | Stageopdrachten van school in het portaal, ruimer uitgeschreven, invullen en "exporteren als PDF wanneer die klaar is" | `learning/stage.mjs:2-6`, `migraties/1043-learning-stage.sql:1-2`, `migraties/1052-learning-stage-tekst.sql:1-2` |
| 30 oktober 2026 | Dennie | gezegd | "vanaf de learning wel weer terug kunnen naar ander scherm in de app.dztechnologies.dev" | `learning.js:28` |
| 30 oktober 2026 | Dennie | besluit | De roadmap uit Groei in de CEO-route: "Ja, toon het daar" | `learning/ceo.mjs:38` |
| 30 oktober 2026 | Dennie | besluit | De opdrachten van route basis langer en moeilijker, met praktijk | `learning/route.mjs:538-540` |
| 3 november 2026 | Dennie | besluit | Per week: "Op maandag gaat de hele week open (3 lessen en 1 opdracht)" | `learning/stof.mjs:344`, `migraties/1085-learning-per-week.sql:1-2` |
| 4 november 2026 | Dennie | gezegd | Learning gaf te veel punten in het seizoen; de punten omlaag en een grens per week | `migraties/1110-seizoen-learning.sql:1-3` |
| 15 november 2026 | Dennie | besluit | Een geverifieerd artikel dat zonder "getest" wijzigt, wordt weer Ongetest: "volgens advies" | `learning/kennis-aanpassen.mjs:199` |
| 16 november 2026 | niet genoemd (review) | regel | Het agent-account beoordeelt en vinkt nooit, ook al telt het in de poort als eigenaar | `learning/routes.mjs:518`, `learning/routes.mjs:543` |
| 18 november 2026 | Dennie | besluit | De kennisbank naar PostgreSQL: "Notion eigenlijk zo snel mogelijk stoppen, omdat er nu 2 databases zijn" | `learning/kennis.mjs:6`, `migraties/1209-kennis-in-postgres.sql:1-4` |
| 19 november 2026 | Dennie | gezegd | Artikelen offline: "Als knop. Net als bij netflix" | `learning.js:12` |
| 23 november 2026 | Dennie | gevraagd | Kennisbank-links met "een soort logica" | `learning/link.mjs:1` |
| 23 november 2026 | niet genoemd (review snelheid) | regel | `?kort` voor Home: zonder de stand van alle stagiairs | `learning/routes.mjs:266` |
| 24 november 2026 | een stagiair (testverslag) | waarneming | "op E-learnings en Kennisbank reageert de knop niet"; daarna Hulp en uitleg als venster | `learning.js:323-324` |
| 26 november 2026 | Dennie | besluit | Route basis telt als stage: "Medewerker, stage aan" | `migraties/1312-stage-route-basis.sql:1-3` |
| 12 december 2026 | Dennie | gevraagd | "Dat de scripts ook in de kennisbank te vinden zijn." Alleen toevoegen, vervallen alleen door de eigenaar | `learning/kennis.mjs:243-244`, `migraties/1415-kennis-bijlagen.sql:1-4` |
| 12 december 2026 | Dennie | gevraagd | De export: "als cloud niet beschikbaar is, dus jij als AI niet beschikbaar bent, dat we alsnog de kennisbank kunnen gebruiken" | `learning/kennis-export.mjs:2-3` |
| 19 december 2026 | niet genoemd (P1) | regel | De weekronde meldt een fout als een persoon dagen heeft maar geen stuk kreeg | `learning/stof.mjs:557` |
| 20 december 2026 | niet genoemd (verbeterpunt 23) | regel | De kern-keuring bij Aanpassen: commando's, IP-adressen, getallen met eenheid en "let op" mogen niet wegvallen | `learning/kennis-aanpassen.mjs:53-55`, `CLAUDE.md:1916-1919` |
