# Care: herkomst

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 14 oktober 2026 | Dennie | besluit | Care-vorm: "vast bedrag + uren erin"; per periode een vast bedrag met inbegrepen uren, meerwerk daarboven; termijn vooraf, meerwerk achteraf na goedkeuring; een gefactureerd contract beëindig je en begin je opnieuw | `migraties/023-care-contracten.sql:1-4`; `CLAUDE.md` (Care-contracten, module 6, besluit 6) |
| 15 oktober 2026 | Dennie | besluit | De overstap: vóór de grens factureerde Harvest; geen overlappende contracten, geen start vóór de laatst gefactureerde uurdatum en geen wissel van facturatiemodel zolang een contract loopt | `CLAUDE.md:719`, `CLAUDE.md:723` (Care-contracten) |
| 5 november 2026 | Dennie | besluit | De Care-reis: "Bouw t framework"; een kalender per contract die een regel elke dag naloopt, in de schaduw te beginnen | `migraties/1134-care-reis.sql:1-4`; `care/reis.mjs:2` (een plan in `plannen/`, buiten de repo) |
| 18 november 2026 | Dennie | besluit | Het Care-rapport: "nu wil ik bij care klanten automatisch zo'n rapport kunnen klaarzetten in deze style, met deze info, kort en krachtig"; de tekst door het model als voorstel, de vaste techneut loopt het na, elk kwartaal vanzelf | `care/rapport.mjs:2-4`; `migraties/1221-care-rapport.sql:1-3`; `CLAUDE.md` (Care-rapport per kwartaal) |
| 19 november 2026 | Dennie | gevraagd | Het doorloopmenu: "zet maar een doorloop menu klaar daarvoor in de notifications" | `care.mjs:139` |
| 19 november 2026 | Dennie | gezegd | Vooraf invullen uit de offerte: "veel van die vragen kan je gewoon invullen vanuit de offerte" | `care.mjs:107` |
| 19 november 2026 | Dennie | besluit | Factuur aan een andere klant dan de eindklant (een partner); het contract blijft bij de eindklant (klantnamen niet overgenomen) | `migraties/1227-care-factuurklant.sql:1-3`; `care.mjs:239` |
| 19 november 2026 | Dennie | gezegd | Het contract komt uit de offerte: "dat contract komt vanuit de offertes, dus als die daar word geaccepteerd dan is het eigenlijk al zo" | `CLAUDE.md` (Care-contract bij akkoord en Care bovenaan) |
| 19 november 2026 | niet genoemd | waarneming | Na een proef bij een klant: alleen taken met support of onderhoud tellen als Care-uur, oude Linear-tickets zonder klant tellen mee, eigen regelwerk valt weg, één monitoringmelding, hooguit zes werkpunten (klantnaam niet overgenomen) | `CLAUDE.md` (Care-contract bij akkoord en Care bovenaan, laatste punt); `care/rapport.mjs:167`, `care/rapport.mjs:175` |
| 25 november 2026 | Dennie | besluit | "alles wat betreft geld is alleen voor mijn ogen"; op de vraag wie nog: "Alleen ik". Daardoor houdt alleen zijn account de rechten `factuur.*` | `server.mjs:320-322` |
| 26 november 2026 | Dennie | besluit | Per maand, versturen via de relay op zijn knop, de welkomstmail: "ik wil echt dat dat deel al klaar staat in de portal en niet als concept in de mail"; "akkoord" op de grenzen (alleen het contactadres, vaste opbouw, hooguit één per periode, eigen schakelaar, alleen ids) | `migraties/1310-care-maand-en-mail.sql:1-5`; `care/rapport.mjs:13-16` |
| 26 november 2026 | Dennie | besluit | Vanzelf versturen: "Met eigen schakelaar" | `care/rapport.mjs:31`; `migraties/1311-care-mail-auto.sql:2` |
| 27 november 2026 | Dennie | besluit | De overstap wordt 28 november: "vanaf morgen" op de vraag of uren en Care-termijnen vanaf 28 november uit het portaal komen | `facturen.mjs:85-86` |
| 2 december 2026 | Dennie | besluit | De Neryx-onboarding als vaste stap van de reis: "Ja, bouwen" | `care/onboardingmail.mjs:2`; `migraties/1335-care-onboarding.sql:1` |
| [onbekend] | niet genoemd | regel | De eerstelijns support staat vast in de code tot het team groeit (namen niet overgenomen) | `care/onboardingmail.mjs:11` |
| [onbekend] | niet genoemd | regel | "ponytail"-keuzes: Care-uren en eigen regelwerk herkend aan de naam; de PDF per proces in het geheugen | `care/rapport.mjs:167`, `care/rapport.mjs:175`, `care/rapport.mjs:553` |

De plannen waar de code naar verwijst (`plannen/klantreis-care-5nov.md`, `plannen/care-maandrapport-neryx-25nov.md`, `plannen/care-onboarding-neryx-2dec.md`) staan niet in de repo en zijn niet gelezen (`care/reis.mjs:2`, `migraties/1310-care-maand-en-mail.sql:2`, `care/onboardingmail.mjs:2`).
