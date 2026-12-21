# Kantoor-hulp: herkomst

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten staan zoals in de bron. Plannen in `plannen/` waar de code naar verwijst, staan buiten de repo en zijn niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 14 oktober 2026 | Dennie | besluit | Een push van de assistent als offertes binnen zijn, met de vraag of er een offerte van moet worden gemaakt; gekozen: via het Kantoor en na zijn ja een concept-offerte | `kantoor/offerte-binnen.mjs:2-4`, `CLAUDE.md:848-851` (kop "Leveranciersofferte binnen → conceptofferte"), `migraties/507-kantoor-offerte.sql:1` |
| 14 oktober 2026 | Dennie | gezegd | *"meld ook op eerdere zakelijke weging"* | `kantoor/offerte-binnen.mjs:46-47` |
| 15 oktober 2026 | Dennie | besluit | De prijsaanvraag: alles opzoeken, kijken waar het in te kopen is en de mails klaarzetten om de offertes bij elkaar te krijgen | `kantoor/prijsaanvraag.mjs:2-4`, `CLAUDE.md:431` |
| 15 oktober 2026 | Dennie | regel | *"niks gebeurt langs mij heen"*: altijd een knop bij de prijsaanvraag | `kantoor/prijsaanvraag.mjs:10-11`, `kantoor/prijsaanvraag.mjs:149` |
| 15 oktober 2026 | Dennie | regel | Nooit de eindklant noemen, ook geen plaats of haven; "een klant" en "levering in Nederland" volstaan | `kantoor/prijsaanvraag.mjs:85` |
| 15 oktober 2026 | Dennie | besluit | Het offertedossier met standaardinstellingen: twee werkdagen opvolgconcept, vier werkdagen push om te bellen, offerte binnen vijf werkdagen, nummer in het onderwerp | `kantoor/dossier.mjs:2-3`, `migraties/510-offertedossier.sql:1-3` |
| 15 oktober 2026 | Dennie | besluit | *"het opvolgconcept en de offerte uit de prijzen mogen vanzelf; het blijven concepten"* | `kantoor/dossier.mjs:80`, `CLAUDE.md:777-778` |
| 15 oktober 2026 | [onbekend] | regel | Leveranciers, adressen en inkoopthreads van het dossier alleen met `tarief.lezen` | `kantoor/dossier.mjs:216` |
| 20 oktober 2026 | [onbekend] | regel | Een geïmporteerde offerte wordt geen offertedossier | `kantoor/dossier.mjs:225`, `CLAUDE.md:373` |
| 27 oktober 2026 | [onbekend] | regel | Ter review gaat voor in de volgende stap van het dossier | `kantoor/dossier.mjs:195` |
| 30 oktober 2026 | [onbekend] | regel | Het opvolgconcept uit de ronde wordt een voorstel in Command; de klik van de eigenaar zet het in Gmail. Verwijst naar de regel "Concepten alleen op Dennies klik" in de root-`CLAUDE.md` (buiten de repo) | `kantoor/dossier.mjs:90`, `kantoor/dossier.mjs:147` |
| 2 november 2026 | Dennie | besluit | Feedback van het team ja, de wekelijkse check-in ook; *"ik zie alles"* | `kantoor/feedback.mjs:2`, `migraties/1062-feedback.sql:1`, `CLAUDE.md:2606-2608` |
| 2 november 2026 | [onbekend] | besluit | Het screenshot gaat nooit naar een model | `kantoor/feedback-claude.mjs:3`, `kantoor/feedback.mjs:5` |
| 4 november 2026 | Dennie | gezegd | *"Vooral een bug. En dan mag je het voor mij gewoon oplossen. Op de achtergrond."* (de feedbackronde van Claude) | `migraties/1088-feedback-claude.sql:1-2` |
| 5 november 2026 | Dennie | gezegd | *"dat eerste deel kan AI ook als de feedback niet helemaal helder is"* (doorvragen) | `migraties/1132-feedback-vraag.sql:1` |
| 13 november 2026 | [onbekend] | waarneming | De eigenaar kreeg nooit bericht van een melding; daarom het belletje | `migraties/1161-feedback-inbox.sql:1-2` |
| 13 november 2026 | Dennie | gevraagd | Zijn gedachten bij een melding zetten, op Uitvoeren zetten en dat het dan wordt uitgevoerd (het besluit) | `migraties/1162-feedback-besluit.sql:1-2` |
| 13 november 2026 | [onbekend] | regel | Melding 18: inzicht voor de melder in wat ermee gebeurt; belletje bij opgelost en uitleg bij opgelost of een vraag | `kantoor/feedback-claude.mjs:58`, `kantoor/feedback.mjs:183` |
| 17 november 2026 | Dennie | besluit | Een feedbackmelding krijgt een titel die zegt waar het over gaat, met de eerste regel eronder | `kantoor/feedback.mjs:107-109` |
| 17 november 2026 | Dennie | besluit | Na Uitvoeren niet met de hand op Klaar: *"dan moet ik niet het op klaar kunnen zetten als ik op uitgevoerd heb gedrukt"* | `kantoor/feedback.mjs:269-270`, `migraties/1199-releases.sql:3` |
| 17 november 2026 | Dennie | besluit | Versiebeheer in het portaal en zien dat er iets met de feedback gebeurt (voortgangsbalk, release) | `migraties/1199-releases.sql:1-3` |
| 17 november 2026 | Dennie | besluit | *"B"*: zelf oplossen en live zetten (`feedback-werk.mjs`) | `kantoor/feedback-werk.mjs:2` |
| 17 november 2026 | [onbekend] | waarneming | Een ronde zonder mens liep tussen 5 en 13 november vast op een toestemmingsvraag | `kantoor/feedback-werk.mjs:2-3` |
| 19 november 2026 | Dennie | besluit | De check-in mag gebouwd worden, *"maar dan moet dat even onder feedback komen. En dus in één dashboard."* | `migraties/1223-checkin.sql:1-2` |
| 19 november 2026 | [onbekend] | besluit | Feedback en de check-in alleen nog in het portaal, waar het team werkt | `app.js:1433`, `app.js:1519` |
| 30 november 2026 | Dennie | besluit | Kies je dashboard: het IT- en het development-dashboard als een soort quiz in het portaal, met meerdere keuzes; op de vraag waar: *"In het portaal"* | `migraties/1326-dashboardkeuze.sql:1-3`, `kantoor/dashboardkeuze.mjs:2-3` |
| 19 december 2026 | [onbekend] | besluit | De feedbackronde zichtbaar in Achtergrond (D5); de indeling legt haar uitkomst vast (P1) | `kantoor/feedback-claude.mjs:13-14`, `kantoor/feedback.mjs:98`, `CLAUDE.md:3965-3970` |
| 20 december 2026 | [onbekend] | regel | Verbeterpunt 17: een melding van iemand buiten admin, techlead en medewerker krijgt alleen een oordeel, geen code | `kantoor/feedback-claude.mjs:18-22`, `CLAUDE.md:3995-3997` |
| 20 december 2026 | [onbekend] | waarneming | Een toetsketen die van buitenaf werd beëindigd gaf exitcode 0 zonder te draaien; sindsdien controleert de uitrol ook het eindwoord | `kantoor/feedback-werk.mjs:46` |
