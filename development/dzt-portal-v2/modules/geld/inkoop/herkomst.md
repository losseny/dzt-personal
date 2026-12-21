# Inkoop: herkomst

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle bronnen hieronder zijn commentaar in de code of in een migratie; de root-`CLAUDE.md` en de plannen waar ze naar verwijzen, staan
buiten de repo en zijn niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 25 oktober 2026 | Dennie | besluit | De eerdere Exact-module (`exact/`) helemaal uit Command; geen concepten meer voor Exact | `CLAUDE.md:1130-1135` (sectie "Facturen naar Exact (20 okt 2026, verwijderd 25 okt 2026)") |
| 2 november 2026 | Dennie | besluit | Een overzicht van inkoopfacturen in Command (nieuw, gecontroleerd, betaald), *"gevuld door de bestaande mailregels en zonder AI"*; er gaat niets naar Exact of naar buiten | `inkoop/inkoop.mjs:1-3`, `migraties/1059-inkoopfactuur.sql:1-3`, `mail/acties.mjs:330` |
| 2 november 2026 | [onbekend] | regel | De sleutel `inkoopfactuur` begint in de schaduw, zoals de andere mailacties | `migraties/1059-inkoopfactuur.sql:33-35` |
| 20 november 2026 | Dennie | besluit | Het Gmail-label `Administratie/- Niet betaalde Facturen` is de bron: label aan is open, label weg is betaald; het portaal leest het label alleen (plan inkoopfacturen en betaaloverzicht, fase 1) | `migraties/1233-inkoop-label.sql:1-4`, `inkoop/inkoop.mjs:94-95`, `inkoop/inkoop.mjs:103-104` |
| 20 november 2026 | Dennie | gezegd | Over de batch: *"of dat ik het in de app samen kan voegen tot een batch, dan kan ik altijd kiezen"* | `migraties/1234-inkoop-betalen.sql:1-2` |
| 20 november 2026 | Dennie | besluit | Een tweede entiteit moet erin (citaat met bedrijfsnaam, niet overgenomen) | `migraties/1234-inkoop-betalen.sql:3` |
| 20 november 2026 | Dennie | besluit | Alles wordt betaald via de eerste entiteit; omzetten doet hij later (citaat met bedrijfsnaam, niet overgenomen) | `inkoop/inkoop.mjs:341-342` |
| 20 november 2026 | [onbekend] | regel | Per leverancier een bevestigd IBAN; een afwijkend IBAN houdt de batch tegen, "bescherming tegen factuurfraude" | `migraties/1234-inkoop-betalen.sql:15-16` |
| 20 november 2026 | Dennie | besluit | *"Ja, bouw fase 2"*: factuurvelden uit de PDF, met een regel | `migraties/1235-inkoop-pdf.sql:1` |
| 26 november 2026 | Dennie | besluit | *"als ik die dan op betaald zet, kan je ze dan doorsturen naar het inkoop adres van exact"*; op de keuze concept of vanzelf: *"2."*; *"ook meteen in gmail op betaald en in de map doorgestuurd en betaald"* | `inkoop/exact.mjs:2-4`, `migraties/1314-inkoop-exact.sql:1-4` |
| 26 november 2026 | [onbekend] | regel | Het vak Inkoop op de projectpagina en project kiezen voor meer facturen tegelijk | `inkoop/inkoop.mjs:254`, `inkoop/inkoop.mjs:263`, `werk/scherm.js:3653` |
| 26 november 2026 | Dennie | besluit | *"Zet dit ook voor facturen op die we vanaf 1 jan gaan versturen uit t portaal maar dan naar verkoop"* | `inkoop/exact.mjs:165-166`, `migraties/1315-verkoop-exact.sql:1-2` |
| 26 november 2026 | Claude | gezegd | Advies: verkoop naar Exact op het moment verstuurd, omdat boeking en btw bij de factuurdatum horen | `inkoop/exact.mjs:166-167` |
| [onbekend] | Dennie | besluit | Verkoop vanaf 27 november 2026, ongeacht de factuurdatum: *"alles wat we altijd verzenden vanaf nu gaat naar exact omgeacht factuur datum"* | `inkoop/exact.mjs:180` |
| 1 december 2026 | Dennie | besluit | Geld krijgt één hoofdscherm met tabs: *"1 goed hoofdscherm (geld), inkoop, verkoop, AMEX, analyse en daaronder de juiste modules"* | `sales/schermen.js:993-994` |
| 4 december 2026 | Dennie | besluit | Verkoop ook naar Exact bij betaald zetten: *"ik wil dat jij gewoon een regel inbouwt dat die automatisch naar dat adres worden gestuurd als het op betaald wordt gezet."* | `inkoop/exact.mjs:173-174`, `migraties/1375-harvest-betaald-portaal.sql:6-9` |
| 14 december 2026 | Dennie | besluit | Labels vanzelf verplaatsen bij Betaald: *"dit mag ook automatisch gaan"*; en een oud gesprek vers uit Gmail: *"3 ja"* | `inkoop/exact.mjs:109`, `inkoop/exact.mjs:150`, `migraties/1448-inkoop-label-verplaatst.sql:1` |
| 14 december 2026 | Dennie | waarneming | Na een batch kon een factuur niet terug: *"kwam der een net mee in de batch maar ik kan hem nu niet opnieuw in een andere batch meenemen"*; daarna de knop Terug naar Gecontroleerd | `sales/schermen.js:1760-1762` |
| 14 en 18 december 2026 | [onbekend] | regel | De PDF-lezer leert Engelse labels, label en waarde op twee regels en punten in het nummer, nagebootst op echte facturen | `inkoop/pdf.mjs:83-85`, `inkoop/toets.mjs:100`, `inkoop/toets.mjs:106` |
