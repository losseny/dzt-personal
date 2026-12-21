# Mail-weging-en-concepten: herkomst

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 9 tot 13 oktober 2026 | Dennie | besluit | De mailacties: een echte vraag van een bekende afzender wordt een todo; offerteaanvraag, leveranciersantwoord en introductie in sales; een leveranciersfactuur een todo plus label; teamwerk een todo plus ticket; een afgewezen offerte een afsluitconcept; koud, onbekend en privé nooit iets | `mail/acties.mjs:2-7` |
| 13 oktober 2026 | Dennie | besluit | De weging verhuist van het CC naar DZT Mail, via het Claude-abonnement; eerst in schaduw | `mail/weging.mjs:2-3`; `migraties/113-mail-weging.sql:1` |
| 13 oktober 2026 | Dennie | besluit | DZT Mail is de enige schrijver van AI-concepten; nooit verzonden | `mail/concepten-ai.mjs:2-4`; `migraties/114-mail-ai-concepten.sql:1` |
| 13 oktober 2026 | Dennie | besluit | Geen verzendstatussen: versturen bestaat niet (later vervangen, zie 23 oktober) | `migraties/106-mail-concepten.sql:2` |
| 13 oktober 2026 | Dennie | besluit | "Gevraagd aan jou" en "Je wacht op"; het wachtoordeel kan alleen verbergen | `migraties/116-mail-gevraagd-wachten.sql:1-2` |
| 13 oktober 2026 | niet genoemd | regel | De lezing van de dag (`dagzin.js`, versie 9) gekopieerd uit het CC; niet hier wijzigen maar in het CC en opnieuw kopiëren, tot het CC uitgefaseerd is (CC v4.0 fase 7) | `mail/cc-dagzin.js:1-2`, `mail/cc-dagzin.js:15` |
| 14 oktober 2026 | Dennie | besluit | Ontwerp A van de handtekening: icoon, accentlijn, gegevens in navy | `mail/concepten.mjs:109`; `handtekening.mjs:2` |
| 14 oktober 2026 | Dennie | gezegd | Na een veeg naar concept een bakje "Concept wordt gemaakt" en na ongeveer twee minuten "Concept klaar", zichtbaar ook na een herstart | `mail/concept-opdracht.mjs:2-3`; `migraties/121-mail-concept-opdracht.sql:1-3` |
| 14 oktober 2026 | niet genoemd | waarneming | Met veertien dagen terug at de achterstand het dagbudget op; daarna drie dagen | `mail/weging.mjs:55` |
| 15 oktober 2026 | Dennie | gezegd | "kunnen we niet meerdere keer wegen?"; het dagbudget ging naar 100 aanroepen | `mail/weging.mjs:56-57` |
| 15 oktober 2026 | Dennie | gezegd | "laten we dit even verhogen naar 50" (AI-concepten per dag) | `mail/concepten-ai.mjs:21` |
| 15 oktober 2026 | Dennie | besluit | Potlood in de agenda: "Automatisch"; ook potlood uit een eerder bericht | `mail/acties.mjs:21`; `mail/weging.mjs:280` |
| 15 oktober 2026 | niet genoemd | waarneming | Alle zes open AI-concepten waren fout; daarna de poort: alleen een concept als er iets aan hem te beantwoorden valt (concept met een naam, niet overgenomen) | `mail/concepten-ai.mjs:217-218` |
| 15 oktober 2026 | Dennie | besluit | Een concept "voor elke vraag van een bekende relatie" | `mail/concepten-ai.mjs:218` |
| 15 oktober 2026 | niet genoemd | regel | Mailopmaak: een herinnering op Je wacht op als AI-concept | `mail/concepten-ai.mjs:391-392` |
| 16 oktober 2026 | Dennie | gezegd | "vergeten emails" | `mail/weging.mjs:362` |
| 16 oktober 2026 | Dennie | gezegd | "Push na 5 werkdagen stilte bij een klantzaak [...] en zet hem op Vandaag bij Nu" | `mail/stil.mjs:2`; `migraties/130-mail-stil.sql:1-2` |
| 16 oktober 2026 | Dennie | besluit | "Eenmalig 60 dagen maar doe die sync dan dinsdag even" (Verzonden aanvullen) | `mail/stil.mjs:113`; `migraties/130-mail-stil.sql:13-15` |
| 21 oktober 2026 | niet genoemd | waarneming | Datacheck: automaten nooit urgent of todo; alleen Cc geen todo; geen link als afspraakzin; één uitnodiging gaf drie concepten | `mail/acties.mjs:106-107`, `mail/acties.mjs:181-182`; `mail/weging.mjs:282`, `mail/weging.mjs:302-303` |
| 22 oktober 2026 | niet genoemd | waarneming | De bug van een offertewijziging per gesprek; daarna één per bericht (verhuisd uit mail-naar-werk op 21 december 2026) | `mail/offertewijziging.mjs:19-20` |
| 22 oktober 2026 | niet genoemd | besluit | Besluit 3: reisinformatie nooit naar een model | `mail/weging.mjs:410` |
| 23 oktober 2026 | Dennie | gezegd | "Concept in Gmail is vaak irritant want ik moet er altijd naar zoeken", daarna "Ok make it sexy and smooth" (de stapel) | `mail/stapel.mjs:2-3`; `migraties/135-mail-concepten-stapel.sql:1-2` |
| 23 oktober 2026 | Dennie | besluit | Versturen alleen op zijn klik, met de knop Verstuur in de conceptstapel | `mail/verstuur.mjs:2-4`; `migraties/136-mail-verstuur.sql:1` |
| 23 oktober 2026 | Dennie | gezegd en besluit | "Miss wil ik een concept ook gewoon verwijderen"; op het voorstel "ok bouw het" | `mail/verwijder.mjs:2-3` |
| 23 oktober 2026 | Dennie | besluit | Offertewijziging: ook een mail klaarzetten aan de distributeur met de vraag om de aanpassingen (naam van de distributeur niet overgenomen; verhuisd uit mail-naar-werk op 21 december 2026) | `mail/offertewijziging.mjs:2-3`; `migraties/606-offertewijziging.sql:1` |
| 23 oktober 2026 | Dennie | gezegd | "alleen open als het dezelfde offerte betreft, en ja dan is het niet done meer"; "alles van het domein" | `mail/acties.mjs:188-189`, `mail/acties.mjs:223` |
| 23 oktober 2026 | niet genoemd | waarneming | 35 van de 48 "geen concept" hadden een vraag aan hem; daarna open vakken in vierkante haken | `mail/concepten-ai.mjs:100-101` |
| 28 en 30 oktober 2026 | Dennie | gezegd en besluit | "iets maakt telkens concepten voor mij, ik wil vanaf nu concepten kunnen klaarzetten vanuit mijn app en niet automatisch"; voorstellen alleen in Command, pas op zijn klik naar Gmail | `migraties/1044-concept-voorstel.sql:1-3`; `CLAUDE.md` (Conceptvoorstellen) |
| 28 en 30 oktober 2026 | niet genoemd | regel | Offertewijziging: beide concepten als voorstel in Command; tot 28 oktober meteen in Gmail; de klik zet ze in Gmail (verhuisd uit mail-naar-werk op 21 december 2026) | `mail/offertewijziging.mjs:226-228` |
| 23 oktober 2026 | niet genoemd | regel | De conceptmeting (`npm run concept-meting`): alleen lezen, alleen tellingen, nooit een onderwerp of tekst | `scripts/concept-meting.mjs:1-2` |
| 29 oktober 2026 | Dennie | besluit | Order: "allebei" (klant een todo met High, leverancier controleren) | `mail/acties.mjs:157` |
| 30 november 2026 | Dennie | gezegd | Home-verbeterpunt 1: "klant wacht" stond bij bedrijven die geen klant zijn; daarna alleen een echte klant | `mail/stil.mjs:41` |
| 4 december 2026 | Dennie | besluit | Adrescontrole: "Ja, allebei"; zijn idee: "dubbele check" | `mail/adrescheck.mjs:2`; `CLAUDE.md` (DZT Mail, Adrescontrole) |
| 4 december 2026 | Dennie | gezegd en besluit | "uiteindelijk antwoord ik veel mails met claude dus misschien is een samenvatting per mail nog wel slimmer?"; op de drie opties "3" | `migraties/1361-mail-samenvatting.sql:1-3`; `mail/samenvatting.mjs:1` |
| 4 december 2026 | niet genoemd | regel | Eigen instructie bij een AI-concept, getypt of ingesproken; de DZT-context in de prompt | `mail/concepten-ai.mjs:88-91` |
| 15 december 2026 | Dennie | gezegd | "ik heb geen idee voor welke klant of partner dit nu is" (securitybot-voorstel) | `mail/stapel.mjs:282` |
| 19 december 2026 | Dennie | besluit | "Bouw alles volgens advies": samenvatting alleen waar ze iets toevoegt en het afzendergeheugen in de schaduw (keuzes 4a en 5) | `migraties/1577-mail-zuinig.sql:1`; `CLAUDE.md:3909` |
| 19 december 2026 | niet genoemd | regel | Oude systeemconcepten in het portaal, alleen lezen; verwijderen via Verwijder | `mail/stapel.mjs:155-158` |
| 20 december 2026 | niet genoemd | regel | Verbeterpunt 18: Zet in Gmail door het agent-account weigert een nieuw adres | `mail/adrescheck.mjs:50-53` |
| 20 december 2026 | niet genoemd | regel | De taak `mail-concept-opdracht` van 15 seconden naar 2 minuten | `server.mjs:1857-1858` |
