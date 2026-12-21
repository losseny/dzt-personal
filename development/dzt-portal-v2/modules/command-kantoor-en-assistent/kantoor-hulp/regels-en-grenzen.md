# Kantoor-hulp: regels en grenzen

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Nooit versturen

- Het dossier, de offerte binnen en de prijsaanvraag maken alleen concepten. Het commentaar zegt "Nooit versturen" (`kantoor/dossier.mjs:14`) en "er bestaat geen verzendcode" (`kantoor/prijsaanvraag.mjs:15`). In de gelezen code roept geen van de drie een verzendroute aan: alleen `POST /api/v1/drafts`, `PATCH`, `POST …/gmail` en `GET` (`kantoor/dossier.mjs:163-170`, `kantoor/prijsaanvraag.mjs:244`). `[gecontroleerd]`
- Wat naar een model gaat, is materiaal en geen opdracht; dat staat in elke prompt (`kantoor/offerte-binnen.mjs:87`, `kantoor/prijsaanvraag.mjs:65`).

## Privé en gegevens naar een model

- Alleen een gesprek dat gewogen is als niet privé gaat naar het Kantoor of een model; geen weging is niets (fail-closed) (`kantoor/offerte-binnen.mjs:45-52`, `kantoor/offerte-binnen.mjs:152-153`, `kantoor/prijsaanvraag.mjs:143`, `kantoor/prijsaanvraag.mjs:203`). Een dossier geldt als zakelijk (`kantoor/offerte-binnen.mjs:151-152`).
- Het screenshot van een melding gaat nooit naar een model; alleen scherm, verwacht en gebeurd (`kantoor/feedback.mjs:4-5`, `kantoor/feedback.mjs:58`, `kantoor/feedback-claude.mjs:3`).
- Een check-in gaat nooit naar een model (`kantoor/feedback.mjs:6-7`); de code roept bij `soort: 'week'` alleen `deelIn` aan voor het verbeterpunt, dat een gewone melding wordt (`kantoor/feedback.mjs:231-234`).
- De prijsaanvraag aan een leverancier bevat geen klantnaam, geen domein of naam van wie er schreef, geen plaats, haven of bedrag; dat keurt de code twee keer (`kantoor/prijsaanvraag.mjs:100`, `kantoor/prijsaanvraag.mjs:238-240`).
- De klanttekst van een conceptofferte bevat geen leveranciersnaam of bedrag; inkoopprijzen moeten letterlijk in de mail van de leverancier staan (`kantoor/offerte-binnen.mjs:116-133`).

## Logs

- Alleen ids en codes, nooit mailtekst, bedragen, de tekst van een melding of het besluit (`kantoor/dossier.mjs:14`, `kantoor/offerte-binnen.mjs:14`, `kantoor/prijsaanvraag.mjs:15`, `kantoor/feedback.mjs:10`, `kantoor/feedback.mjs:287`, `kantoor/dashboardkeuze.mjs:6`, `kantoor/dashboardkeuze.mjs:63`).

## Audit

| Audit-actie | Wanneer | Vindplaats |
|---|---|---|
| `offerte.dossier_aanvraag` | Klantaanvraag met de hand gekoppeld | `kantoor/dossier.mjs:237` |
| `offerte.dossier_inkoop` | Verstuurde prijsaanvraag met de hand gekoppeld | `kantoor/dossier.mjs:250` |
| `kantoor.<soort>`, `kantoor.nee_<soort>` | Ja of Nee op een voorstel in het Kantoor (`offerte`, `prijsaanvraag`, `opvolgconcept`) | `kantoor/routes.mjs:142`, `kantoor/routes.mjs:167` (module kantoor-motor) |

De routes van feedback en de dashboardkeuze schrijven geen audit; alleen een logregel met id en code (`kantoor/feedback.mjs:230`, `kantoor/feedback.mjs:253`, `kantoor/feedback.mjs:287`, `kantoor/feedback.mjs:298`, `kantoor/dashboardkeuze.mjs:63`). `[gecontroleerd]`

## Eén keer

- Elke stap van de dossierronde legt eerst vast en handelt dan, zodat een crash geen tweede concept of push geeft (`kantoor/dossier.mjs:79`, `kantoor/dossier.mjs:87`, `kantoor/dossier.mjs:100`, `kantoor/dossier.mjs:107`, `kantoor/dossier.mjs:121`).
- Melding offerte binnen: één per gesprek per versie; melding offerteaanvraag: één per mailactie; dagmelding dossiers: één per dag (`kantoor/motor.mjs:1124`, `kantoor/motor.mjs:1136`, `kantoor/motor.mjs:1158`).
- Concepten in DZT Mail met een vaste sleutel per opdracht (`kantoor/dossier.mjs:162`, `kantoor/prijsaanvraag.mjs:242`, `kantoor/motor.mjs:841-842`).
- Een melding met dezelfde `uuid` maakt niets nieuws (`kantoor/feedback.mjs:248-249`); een check-in is één per persoon per week (`migraties/1062-feedback.sql:34`); een verbeterpunt één per check-in (`kantoor/feedback.mjs:223`); een belletje één per sleutel (`kantoor/feedback.mjs:141`, `kantoor/feedback-claude.mjs:61`).

## Wie ziet wat bij feedback

- De melder ziet zijn eigen meldingen zonder de indeling van het model, zonder het besluit van de eigenaar en zonder commit (`kantoor/feedback.mjs:183-190`).
- De eigenaar ziet alles met naam (`kantoor/feedback.mjs:163-178`). Alleen hij zet de stand (`kantoor/feedback.mjs:261`).
- De agent nooit (`kantoor/feedback.mjs:93`, `kantoor/dashboardkeuze.mjs:35`).

## Werkdagen en stille uren

- De dossierronde stuurt opvolgen, bellen en de streefdatum alleen op werkdagen van 08:00 tot 20:00 en niet in de rust van de eigenaar (`kantoor/dossier.mjs:49-50`, `push.mjs:16`, `push.mjs:107`). Verzending, antwoord en het vullen door de calculator kennen die grens niet (`kantoor/dossier.mjs:52-77`, `kantoor/dossier.mjs:113-128`).
