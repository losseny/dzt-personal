# Klantportaal: herkomst

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten alleen zoals ze in de bron staan. Waar een citaat een klantnaam of de naam van een klantcontact bevat, staat de strekking zonder die naam.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 10 november 2026 | Dennie | gezegd | Van een taak alleen wat met de klant besproken moet worden: "Alleen puur wat we met de klant moeten bespreken" | `klantportaal/routes.mjs:311-312` |
| 17 november 2026 | Dennie | besluit | Het klantportaal bouwen met een democlant: "ga maar bouwen ... in DZT Portal een demo klant ... met allerlei tickets en dergelijke" | `migraties/1189-klantportaal.sql:1-3`; `CLAUDE.md` (Mijn DZT: het klantportaal) |
| 17 november 2026 | Dennie | besluit | Een fictieve democlant: "doe maar een fictieve klant voor nu. Wel gekoppeld in DZT ... met allerlei tickets en dergelijke" | `klantportaal/demo.mjs:2-3` |
| 17 november 2026 | Dennie | gezegd | Versie 3 van het scherm: "dzt-style. Dus menu rechts etc. Minder ai meer overzicht per pagina" | `klantportaal/scherm.js:4` |
| 18 november 2026 | Dennie | besluit | Eigen login zonder Cloudflare: "ik wil het klantenportaal niet via Cloudflare doen ... gewoon een HTTPS met eigen login en 2FA" | `klantportaal/login.mjs:2`; `migraties/1213-klant-login.sql:1-2` |
| 18 november 2026 | Dennie | besluit | Een fout wachtwoord telt niet mee voor het slot; wachtwoord raden geeft geen slot | `klantportaal/login.mjs:7`, `klantportaal/login.mjs:510`; `klantportaal/inlogfout.mjs:5` |
| 18 november 2026 | Dennie | gezegd | "versleutelde wachtwoorden en 2FA en een optie om passkey aan te zetten"; bij herstel "herstelcodes bij het aanmaken; kwijt = een link die DZT maakt en zelf deelt" | `migraties/1214-klant-herstel-passkey.sql:1-2` |
| 18 november 2026 | Dennie | besluit | De DZT-login voor andere apps, eerst Pand: "gebruik gewoon de huidige DZT-pand als eerste test"; voor wie: "Klanten én het DZT-team" | `migraties/1215-login-apps.sql:1-2`; `klantportaal/login.mjs:18-20` |
| 18 november 2026 | Dennie | gezegd | "kan je hier geen link zetten of overzicht?" (de apps op de inlogpagina) | `klantportaal/login.mjs:560` |
| 18 november 2026 | Dennie | besluit | Logins voor de klant: "Alleen gemarkeerde logins, na code" | `klantportaal/routes.mjs:8`; `klantportaal/scherm.js:696` |
| 18 november 2026 | Dennie | besluit | Meekijken door een projectleider in het portaal van zijn klant (citaat noemt een klant, niet overgenomen) | `klantportaal/routes.mjs:206-210` |
| 18 november 2026 | Dennie | gezegd | "security en sign out is beetje vaag": het account onderaan in het menu | `klantportaal/scherm.js:89` |
| 18 november 2026 | Dennie | gezegd | "kijken naar locaties en de camera die daaraan hangt ipv camera" | `klantportaal/scherm.js:123` |
| 18 november 2026 | Dennie | besluit | Een hostnaam als apparaatnaam wordt "Server 1" (volgens advies); later teruggedraaid op 20 november | `CLAUDE.md` (Mijn DZT: het klantportaal, v3); `klantportaal/routes.mjs:74-77` |
| 18 november 2026 | Edwin | gevraagd | "vier versies van het verslag ... alleen de laatste versie laten zien?" | `klantportaal/routes.mjs:96` |
| 18 november 2026 | Edwin | gezegd | "de fases voegen niets toe. En zijn in het Nederlands" | `klantportaal/routes.mjs:313` |
| 18 november 2026 | Edwin | gezegd | "Laat zo min mogelijk niet relevante dingen zien"; Maintenance "alleen áls er een maintenance agreement is" | `klantportaal/scherm.js:60-61` |
| 18 november 2026 | Edwin | gezegd | Over de apparatenlijst bij Documentation: "Lijst van cameras etc, wat voeg dat toe?"; documenten als "een vrije ruimte waar we PDFs kunnen delen" | `klantportaal/scherm.js:675-676` |
| 19 november 2026 | Dennie | besluit | "Verwerk Edwins punten maar gewoon in mijn DZT, dat is prima" (acties met houder, aan wie, ticket met berichten) | `migraties/1222-mijn-gesprek.sql:2-3` |
| 19 november 2026 | Edwin | gezegd | Acties "met een actiehouder, maar dat kan ook iemand bij DZT zijn"; "dat de klant in ieder geval commentaar erop kan geven"; "hoe het ticket system werkt" | `klantportaal/routes.mjs:314`, `klantportaal/routes.mjs:561-562` |
| 19 november 2026 | Edwin | gezegd | Een medewerker kiezen bij een vraag (citaat noemt een persoon, niet overgenomen) | `klantportaal/routes.mjs:42` |
| 19 november 2026 | Edwin | gezegd | "een filterfunctie zodat die kan kiezen voor alle acties die op zijn naam staan" | `klantportaal/scherm.js:293` |
| 19 november 2026 | Dennie | gezegd | "gewoon 1 tot en met 6" (Waiting for you alleen met een vraag; de stand bovenaan) | `klantportaal/routes.mjs:158`, `klantportaal/scherm.js:183` |
| 19 november 2026 | Dennie | gezegd | "de klant ziet alles read only en kan changes requesten" | `klantportaal/routes.mjs:358` |
| 20 november 2026 | Dennie | besluit | Volledige documentatie: "zorg ook even dat die documentatie volledig is, dat is prima zolang er geen wachtwoorden in staan" en "compleet en compact en overzichtelijk" | `klantportaal/routes.mjs:74-75`, `klantportaal/routes.mjs:390-392` |
| 20 november 2026 | Dennie | besluit | De integrator ziet zijn eindklanten: "de integrator ziet alles van zijn eindklant" (de rest van het citaat noemt klanten, niet overgenomen) | `klantportaal/routes.mjs:215-219` |
| 20 november 2026 | Dennie | besluit | Code per mail: "email opgeven, one time code, invullen, password instellen"; op de grenzen "Ja, met die grenzen" | `klantportaal/klantmail.mjs:2-3`; `migraties/1240-klantlogin-mail.sql:1-3` |
| 20 november 2026 | Dennie | besluit | Verzendweg "Workspace-relay" | `klantportaal/smtp.mjs:2` |
| 20 november 2026 | Dennie | gezegd | "beter een wizard van maken om 2fa aan te zetten" | `klantportaal/login.js:54` |
| 20 november 2026 | Dennie | besluit | De offerte als webpagina: "Ik wil offertes niet meer als PDF versturen, maar als webpagina in dit portaal ..." | `webofferte/webofferte.mjs:2-4`; `migraties/1232-webofferte.sql:1-2` |
| 20 november 2026 | Dennie | besluit | Besluiten op de webpagina 7 jaar bewaren, met IP, user-agent en e-mail | `migraties/1232-webofferte.sql:10` |
| 20 november 2026 | Dennie | gezegd | Sjabloon: "een template in dzt-style en niet zo'n rare offerte als dit" | `webofferte/sjabloon.mjs:1` |
| 20 november 2026 | Dennie | besluit | Een collega mag de webofferte van een klant inzien als projectleider (citaat noemt een klant, niet overgenomen) | `webofferte/webofferte.mjs:334-335` |
| 20 november 2026 | Dennie | gezegd | "in de offerte fase heeft een klant geen documentatie etc van dat project buiten de offerte" | `klantportaal/scherm.js:64` |
| 20 november 2026 | Dennie | besluit | Per klant alleen offertes en contracten: "deze area is echt alleen voor offertes en contracten" | `migraties/1242-klant-alleen-offertes.sql:1-2` |
| 20 november 2026 | Dennie | gezegd | "een automatische netwerktekening, hoe het dan in elkaar zit" | `klantportaal/scherm.js:535` |
| 20 november 2026 | Dennie | gezegd | "die documentation juist in de webpagina met een optie om een pdf te downloaden" | `klantportaal/scherm.js:372` |
| 20 november 2026 | Dennie | gezegd | Het blok voor de klant: "What DZT needs from you is niet hoe we t willen, Open Quotes or Questions from dzt" | `klantportaal/scherm.js:221` |
| 20 november 2026 | Dennie | gevraagd | Het opleverrapport en de voortgang tonen: "Ook de voortgang" | `klantportaal/routes.mjs:310`; `klantportaal/scherm.js:198` |
| 20 november 2026 | Dennie | besluit | Uitnodigen per mail: "ik kan iemand in het portaal uitnodigen, zij krijgen dan een link om in te loggen met hun email adress" | `klantportaal/routes.mjs:728-729` |
| 23 november 2026 | Dennie | besluit | MFA verplicht voor alle klanten: "Alle klanten" | `klantportaal/login.mjs:25`, `klantportaal/login.mjs:104`, `klantportaal/login.mjs:420` |
| 23 november 2026 | Dennie | gezegd | De ticketlijst "onoverzichtelijk" | `klantportaal/routes.mjs:169`, `klantportaal/scherm.js:423` |
| 24 november 2026 | Dennie | besluit | Meekijken per offerte: "Meekijken bouwen" | `migraties/1287-offerte-meekijker.sql:1-2` |
| 24 november 2026 | Claude | besluit | Interne opmerkingen voor een meekijker in plaats van alleen lezen | `CLAUDE.md` (De offerte als webpagina in Mijn DZT, Meekijken per offerte) |
| 25 november 2026 | `[onbekend]` | besluit | "geld alleen voor mij, op elk adres" | `klantportaal/routes.mjs:202-203` |
| 26 november 2026 | Dennie | gevraagd | Voorkeuren: "dat ze dan ook in het portaal kunnen aangeven hoe vaak willen ze dan een report krijgen" | `klantportaal/routes.mjs:517` |
| 27 november 2026 | Dennie | gezegd | "fix dus eerst t klanten portaal zodat t klopt met wat er echt staat" | `klantportaal/routes.mjs:171`; `migraties/1319-mijndzt-klopt.sql:1` |
| 27 november 2026 | Dennie | gezegd | "koppel bolletjes aan echte camera documentatie met fotos van het model en info" | `klantportaal/routes.mjs:414-415` |
| 27 november 2026 | Dennie | besluit | Persoonlijke link: "Maak t nog wel wat makkelijker om de offerte in te zien ipv password etc", "Wel iets van beveiliging maar niet zelfde level als mydzt", "Ja goed toch" | `webofferte/link.mjs:2-3`; `migraties/1320-offerte-link.sql:1-2` |
| 27 november 2026 | Dennie | besluit | "bouw de code per mail bij accepteren" | `webofferte/linkcode.mjs:2`; `migraties/1322-offerte-link-code.sql:1-2` |
| 29 november 2026 | Dennie | besluit | Antwoorden onder vragen op de webpagina: koos "A en B", alleen hij antwoordt | `webofferte/webofferte.mjs:280-281` |
| 3 december 2026 | Dennie | besluit | De keuze voor de nieuwsbrief uit beeld: "ja begin met stap 1 en daarna 2" | `klantportaal/scherm.js:489-490` |
| 14 december 2026 | Dennie | gezegd | "Het tabblad beveiliging bij My DZT is ook een hele slimme" | `klantportaal/scherm.js:410` |
| 20 december 2026 | Dennie | besluit | Verbeterpunten Klant en invoer volgens advies: "zolang t operatie niet in gevaar brengt en t mij nu geen extra werk geeft"; codes tellen in de database, wachtwoordrem, meekijken zonder geld, toestel 30 dagen, Overal afmelden | `CLAUDE.md` (Klant en invoer: verbeterpunten van 20 december 2026); `migraties/1611-inlog-fouten.sql:1-7`; `migraties/1612-klanttoestel-30-dagen.sql:1`; `klantportaal/routes.mjs:202-203`, `klantportaal/routes.mjs:706-707` |
