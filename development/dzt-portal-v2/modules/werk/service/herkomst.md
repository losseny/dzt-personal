# Service: herkomst

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Namen van medewerkers staan hier alleen als degene die iets besloot, zei of voorstelde, zoals in de bron. Een citaat staat alleen als het zo in de bron staat.

| Datum | Wie | Soort (besluit, gezegd, gevraagd, waarneming, regel) | Wat | Bron |
|---|---|---|---|---|
| 7 september 2026 | Dennie | gevraagd | De arm/disarm-meldingen van één klantsysteem uit de Linear-triage afvinken, maar noteren dat ze langskwamen en melden als ze uitblijven | `triage/triagezeef.mjs:4-9` |
| 8 september 2026 | Dennie | besluit | Nieuwsbrieven en reclame in de triage: *"Automatisch sluiten"* | `triage/bulkmail.mjs:4-10`; `migraties/505-triage.sql:1-2` |
| 29 oktober 2026 | Dennie | besluit | *"linear support kan je al gaan bouwen"*: fase 1 is een spiegel van Linear die alleen leest, plus uren op tickets | `migraties/1020-werk.sql:1-4` |
| 29 oktober 2026 | Dennie | besluit | Taaktemplates: *"eigenlijk moeten we naar taak templates kijken. Camera preconfig, health check, upgrade, migratie, nieuwe offerte, Milestone Config"*, gekozen: *"Linear + Command"* | `klus/templates.mjs:2-4` |
| 30 oktober 2026 | Dennie | besluit | De host heet `service.` in plaats van `support.` | `server.mjs:247` |
| 30 oktober 2026 | Dennie | gezegd | Wil snel van Linear af; daarom haalt de spiegel de bijlagen binnen voordat Linear wordt opgezegd | `migraties/1045-werk-bijlagen.sql:1-5`; `CLAUDE.md` (DZT Werk: bijlagen uit Linear) |
| 4 november 2026 | Dennie | gezegd | *"bij support zie ik 'status, toewijzingen en opmerkingen wijzig je nog in Linear', dat is niet zo, ik wil alles hierin hebben"*: de overstapschakelaar | `migraties/1091-werk-schrijver.sql:1-2`; `werk/OVERSTAP.md:3` |
| 4 november 2026 | Dennie | besluit | *"Ja, ombouwen"*: andere schermen lezen tickets na de overstap uit `werkitem` | `werk/lezers.mjs:2` |
| 4 november 2026 | Dennie | besluit | *"B eerst"*: pakket B (labels, bulk, cijfers, push, terugkerende tickets) | `migraties/1120-werk-labels.sql:1`; `migraties/1122-werk-terugkerend.sql:1` |
| 4 november 2026 | Dennie | besluit | *"Ja, bouw dat"*: de brug voor supportmail en de inkoopstatus | `migraties/1099-werk-brug-inkoop.sql:1` |
| 4 november 2026 | Dennie | besluit | De supportmailbox als lid van de groep; antwoorden als concept in Gmail (punt 2, optie a) | `werk/support.mjs:2-4`; `CLAUDE.md` (pakket A) |
| 4 november 2026 | Dennie | gezegd | Bij SER-191: *"wat is het laatste contact? wat is de volgende stap? ik snap dat nu niet"*: Stand van zaken | `werk/kern.mjs:356` |
| 4 november 2026 | Dennie | gezegd | *"zorg dat zoeken werkt"* | `werk/routes.mjs:262` |
| 5 november 2026 | Dennie | gezegd | *"diegene met prio komt bovenaan"*, ook in tickets | `werk/kern.mjs:249` |
| 6 november 2026 | Dennie | besluit | Storingen per apparaat in plaats van losse meldingen; keuze 2 *"Ja 30 min"* | `werk/storing.mjs:2-4`, `werk/storing.mjs:10`; `migraties/1135-storingen.sql:1-5` |
| 6 november 2026 | Dennie | besluit | De stagepool: taken die het team naar de stagiair kan offloaden; op het plan *"Ok doen"* | `migraties/1137-stagepool.sql:1-4` |
| 8 november 2026 | Dennie | gevraagd | *"de triage koppelen aan projecten en dan aan hardware"* | `migraties/1140-triage-hardware.sql:1-2`; `werk/scherm.js:331` |
| 9 november 2026 | Dennie | besluit | *"Ik wil niks met de hand doen"*: het apparaat leert klant en project van zijn ticket; *"Ja"* op hardware vanzelf in de documentatie | `werk/storing.mjs:108`, `werk/storing.mjs:216` |
| 10 november 2026 | Dennie | gezegd | *"Ik heb nog steeds het overzicht niet"*: Wie doet wat | `werk/routes.mjs:681`; `werk/signalen.mjs:1` |
| 15 november 2026 | Dennie | besluit | *"Rond de uitfasering van Linear voor DZT Service zelfstandig af"*: sluiten, Wie doet wat, de snelle acties, klantcontact | `migraties/1168-service-los.sql:1-2`; `CLAUDE.md` (Service zonder Linear) |
| 15 november 2026 | Dennie | besluit | Dezelfde opdracht noemt ook de overdracht van het open werk van een collega: Vraag update en de overdracht (SVC-61 tot en met SVC-64); de schakelaar `werk.overdracht` aan *"op Dennies opdracht van 15 nov 2026"* | `migraties/1168-service-los.sql:1-2`, `migraties/1168-service-los.sql:68`; `werk/overleg.mjs:1-2` (naam van de collega niet overgenomen) |
| 15 november 2026 | `[onbekend]` | regel | Antwoorden op een verzoek mag wie het werk nu heeft, niet wie het ooit had (review van 15 november) | `werk/overleg.mjs:206` |
| 16 november 2026 | `[onbekend]` | regel | Twee keer tegelijk een overdracht maken geeft 409 in plaats van 500 (review van 16 november) | `werk/overleg.mjs:237` |
| 17 november 2026 | Dennie | besluit | *"Alle 4 volgens advies"* op de review van 16 november: de overdracht neemt ook de projectleider mee | `migraties/1186-overdracht-leider-heropen.sql:1-6` |
| 16 november 2026 | Dennie | gevraagd | Bij SER-783: probleem, plek, apparaat, beoogde oplossing, inlogmethode, wie en waar binnen: In het kort | `migraties/1169-ticket-in-het-kort.sql:1-2` |
| 16 november 2026 | Dennie | besluit | *"Ja, bouw de knop"*: Leg uit met AI | `migraties/1170-ticket-uitleg.sql:1` |
| 17 november 2026 | Dennie | besluit | *"Alle 4 volgens advies"*: heropenen bij een klantmail achter een eigen schakelaar | `migraties/1186-overdracht-leider-heropen.sql:1`, `migraties/1186-overdracht-leider-heropen.sql:7` |
| 18 november 2026 | Dennie | gezegd | *"doorsturen naar iemand, op naam zetten, comments geven, link naar klant"* op een storingskaart | `werk/storing.mjs:287` |
| 19 november 2026 | Dennie | besluit | Care-klant met *"een goud randje"*; *"sluit de demo-klant uit"* | `werk/kern.mjs:14-19` |
| 19 november 2026 | Edwin | gevraagd | Een ticket openen met de berichten erin: een bericht aan de klant in Mijn DZT | `werk/routes.mjs:591-592`; `migraties/1222-mijn-gesprek.sql:1-3` |
| 24 november 2026 | Dennie | besluit | Een ticket of melding die 5 dagen geen nieuwe melding krijgt, sluiten | `werk/storing.mjs:27`; `migraties/1289-oplevering-zonder-handtekening.sql:9-10` |
| 24 november 2026 | Dennie | gezegd | Nieuwsbrieven en meldingen *"mag je sowieso filteren"* in de brug | `werk/spiegel.mjs:295` |
| 25 november 2026 | Dennie | gevraagd | *"In de comments, tickets of wat dan ook, dat je foto's kan toevoegen."* | `migraties/1298-opmerking-foto.sql:2` |
| 25 november 2026 | Dennie | gezegd | *"meteen kunnen sluiten"* en *"wat overzichtelijker"* op Tickets | `werk/scherm.js:316` |
| 27 november 2026 | Dennie | gezegd | *"fix dus eerst t klanten portaal zodat t klopt met wat er echt staat"*: titel voor de klant en Niet tonen in Mijn DZT | `werk/routes.mjs:207`; `migraties/1319-mijndzt-klopt.sql:1` |
| 2 december 2026 | Dennie | gevraagd | Een chatfunctie voor troubleshooting die eerst in de kennisbank zoekt, dan redeneert en zoekt op internet, met injectieblokkades | `werk/troubleshoot.mjs:2-4` |
| 4 december 2026 | Dennie | besluit | *"Ja, volgens advies"*: het Dev-bord | `werk/routes.mjs:289`; `migraties/1370-dev-bord.sql:1` |
| 4 december 2026 | Dennie | gezegd | Overig op support *"per week word opgeschoond"*; systeemmail op support@ is *"geen spam maar wel mails die bij support binnenkomen (maar geen support)"*; *"ook niet op mijn naam zetten als todo"* | `werk/support.mjs:74-75`, `werk/support.mjs:109`, `werk/spiegel.mjs:298`; `migraties/1357-support-overig.sql:1-2` |
| 4 december 2026 | Dennie | gezegd | *"deze @ werkt niet"*: het antwoord noemt wie gemeld werd | `werk/routes.mjs:613` |
| 6 december 2026 | Dennie | besluit | Op K1-K7 van het escalatieplan: *"Ja, volgens advies"* | `werk/escalatie.mjs:2-3`; `migraties/1390-support-escalatie.sql:1-2` |
| 11 december 2026 | Dennie | besluit | Geen servicecontract: werk vooraf afstemmen; ook de integrator telt; naar aanleiding van werk bij een klant zonder contract | `werk/kern.mjs:20-24`; `werk/toets-geencontract.mjs:1` |
| 13 december 2026 | Jona, Losseny, Dennie | besluit | Ticket sluiten met een interne opmerking: voorstel van Jona met aanvullingen van Losseny; Dennie: *"Goed voorstel, ik ben voor"* | `werk/kern.mjs:31-34` |
| 13 december 2026 | Losseny, Dennie | besluit | Losseny vroeg *"een mail en een duidelijke melding op de homepage die blijft terugkomen tot iemand hem oppakt"*; Dennie: *"Volgens advies, … en mail mag er wel in"*: de escalatie aan, met mail bij trap 3 | `migraties/1431-escalatie-mail.sql:1-4`; `werk/escalatie.mjs:10-12` |
| 14 december 2026 | Dennie | besluit | Op het triagefilter en de escalatie: *"allebei aan"*; *"reclame, etc niet meenemen"*; nachtelijke meldingen samenvoegen behalve bij een 24/7 Care-klant | `werk/escalatie.mjs:30-31`, `werk/escalatie.mjs:183`; `werk/support.mjs:88`; `migraties/1456-triage-filter.sql:1-3` |
| 15 december 2026 | `[onbekend]` | regel | De Care-melding van Milestone wordt geen ticket maar gaat naar de licentielijst | `werk/support.mjs:180`; `werk/spiegel.mjs:299` |
| 17 december 2026 | Dennie | besluit | *"en alle dev dingen naar de dev module"*: een ticket naar Dev en terug | `werk/routes.mjs:213` |
| 17 december 2026 | Dennie | besluit | Over de tickets die vanzelf ontstaan: *"zet dit maar helemaal stop"*: de schakelaar `werk.brug` | `migraties/1510-werk-brug.sql:1-3`; `werk/spiegel.mjs:274` |
| 18 december 2026 | Dennie | besluit | Minder meldingen (feedback 44 en 46): *"volgens advies"*; trap 1 en 3 naar de verantwoordelijke, trap 2 naar het team uit het rooster; de securitybot één belletje per dag | `werk/escalatie.mjs:17-20` |
| 19 december 2026 | Dennie | besluit | *"Bouw alles volgens advies"* (keuze 15): ook de techlead zet het rooster | `werk/escalatie.mjs:204-205` |
| 19 december 2026 | `[onbekend]` | waarneming | Een droogloop over 60 dagen: de systeemafzender van Neryx telt als binnenkomende mail; meer reclame wordt systeemmail; een ticket uit de mailbox telt in de escalatie | `werk/support.mjs:49-51`, `werk/support.mjs:82`; `werk/escalatie.mjs:32-33` |
| 19 december 2026 | `[onbekend]` | besluit | De intake in de schaduw is zichtbaar voor het team, zodat het team de schaduwweek kan vergelijken | `werk/support.mjs:356-357` |
| 19 december 2026 | `[onbekend]` | regel | De droogloop van de intake: alleen lezen uit Linear, voor de schaduwweek na 5 januari (SVC-65) | `scripts/intake-droogloop.mjs:1-4`; `CLAUDE.md:2555` |
| `[onbekend]` | `[onbekend]` | regel | Het beheerscript van de triagezeef hoort bij "CC v4.0 fase 6" | `scripts/triage.mjs:1` |

Waar een plan in `plannen/` wordt genoemd (bijvoorbeeld `plannen/dzt-werk-plan-29okt.md`, `plannen/escalatie-support-6dec.md`), staat het buiten de repo en is het niet gelezen.
