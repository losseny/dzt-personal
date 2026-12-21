# Project-uitvoering: herkomst

**Module:** [Project-uitvoering](project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Namen van klanten en projecten die in de bronnen bij een besluit staan, zijn niet overgenomen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 20 november 2026 | Dennie | gevraagd | Een opleverpagina met alle opleverpunten uit de todo's en de offerte, vinkjes en een plek om digitaal te ondertekenen; het systeem maakt het rapport | `oplevering/oplevering.mjs:2-4`; `migraties/1229-oplevering.sql:1-3`; `CLAUDE.md` (De oplevering per project) |
| 20 november 2026 | `[onbekend]` | regel | De opleverpagina eerst op één project als proef | `CLAUDE.md:3207` (De oplevering per project) |
| 20 november 2026 | Dennie | gevraagd | Een sectie in het project voor gebeurtenissen en extra werk, met de keuze wat in het eindrapport komt (feedback 25) | `migraties/1241-projectlog-rapport.sql:1-2`; `oplevering/oplevering.mjs:35` |
| 20 november 2026 | Dennie | gezegd | Op de vraag wat de klant van de oplevering ziet: "Ook de voortgang" | `oplevering/oplevering.mjs:157`; `CLAUDE.md:3222-3223` |
| 20 november 2026 | Mahir | gevraagd | De aftekenlijst als PDF en het rapport in één keer compleet | `CLAUDE.md:3227-3228` |
| 20 november 2026 | Dennie | besluit | "voeg knoppen en functies samen als het kan"; op de drie keuzes "Ja, volgens advies": het hele rapport met het installatiedeel in Reports | `CLAUDE.md:3228`; `oplevering/oplevering.mjs:254` |
| 20 november 2026 | Dennie | besluit | Onderweg en Binnen: een tracker voor spullen die binnenkomen, afvinken met foto; "Ja, volgens advies" op K1 tot en met K5 (het team en stagiairs, foto verplicht, belletje en push aan leider en uitvoerder, de verzendmail eerst in de schaduw, losse pakketten zonder project) | `ontvangst/ontvangst.mjs:2-13`; `migraties/1260-ontvangst.sql:1-5` |
| 20 november 2026 | Dennie | besluit | Licenties zijn onderweg digitaal en komen als orderbevestiging; gekozen "Vanzelf via de mail" | `migraties/1261-ontvangst-digitaal.sql:1-3`; `CLAUDE.md:3284-3287` |
| 24 november 2026 | Dennie | besluit | "finale rapport moeten ik ook al kunnen maken zonder handtekening, aangezien we die niet altijd krijgen" | `oplevering/oplevering.mjs:385`; `migraties/1289-oplevering-zonder-handtekening.sql:2-3` |
| 24 november 2026 | Dennie | besluit | Online akkoord in plaats van een PDF laten tekenen: "simpel, uitnodiging op mail, code terug en dan inloggen, geen account geen ww voor dat deel", "idd integrator en eindklant", op de grenzen "Ja, allebei" | `oplevering/akkoord.mjs:2-4`; `migraties/1290-oplevering-akkoord.sql:1-3` |
| 25 november 2026 | Dennie | gevraagd | "hoe kan ik nu makkelijk een pakbon maken, printen en opslaan in het klanten portaal?", daarna "Bouw een knop" en "die allemaal wel samen in 1 database komen maar op elke klant te zien is" | `pakbon/pakbon.mjs:2-3`; `migraties/1301-pakbon.sql:1-2` |
| 25 november 2026 | Dennie | regel | Een pakbon maken alleen de eigenaar ("rapporten erin alleen zijn klik") | `pakbon/pakbon.mjs:11` |
| 26 november 2026 | Dennie | besluit | De getekende pakbon uploaden; op het voorstel "Ja, bouw beide" | `pakbon/pakbon.mjs:12-15`; `migraties/1313-pakbon-getekend.sql:1-2` |
| 27 november 2026 | Dennie | besluit | Voortgang per project met een werklijst uit een sheet, dashboard, dagelijkse status-PDF en mailvoorstel; "voor elke integratorklus vanaf nu" | `voortgang/voortgang.mjs:2-4`; `migraties/1316-voortgang.sql:1-4` |
| 30 november 2026 | Dennie | besluit | Fase 2 (scope en levering) mag beginnen: "ja" | `scope/scope.mjs:2`; `migraties/1328-scope-levering.sql:1-2` |
| 2 december 2026 | Dennie | gevraagd | Licenties en Care Plus moeten in het project duidelijk naar voren komen: "Hebben we die SLC? ..." | `licentie/licentie.mjs:2-3`; `migraties/1331-project-auto.sql:29-30` |
| 2 december 2026 | Dennie | gevraagd | Een pakbon in het Engels | `migraties/1337-pakbon-taal.sql:1-2` |
| 3 december 2026 | `[onbekend]` | waarneming | Chrome doet seconden over een PDF; daarom eerst het rapport, dan vergrendelen; een mail na het antwoord mag nooit gooien | `oplevering/oplevering.mjs:250-251`, `oplevering/akkoord.mjs:62`, `oplevering/akkoord.mjs:192-193` |
| 7 december 2026 | Mahir, Dennie | gevraagd, besluit | Melding 30 van Mahir; Dennie: "los dit op": een mailvoorstel na tekenen of afronden | `oplevering/oplevering.mjs:16`; `migraties/1391-oplevering-mailvoorstel.sql:1` |
| 8 december 2026 | `[onbekend]` | waarneming | De akkoordmail stopte als `ingetrokken` omdat hij voor de COMMIT liep; nu wacht hij op de rij | `oplevering/akkoord.mjs:67-69` |
| 11 december 2026 | Dennie | besluit | Zonder dagstatus elke dag alleen bijwerken: "A en alleen bijwerken klant bij aanvraag" | `voortgang/routes.mjs:231-232`; `voortgang/routes.mjs:10-11` |
| 12 december 2026 | `[onbekend]` | regel | Eén sectie als PDF, altijd het documentatierapport zonder aftekenlijst | `oplevering/oplevering.mjs:324` |
| 13 december 2026 | Losseny, Dennie | besluit | Het portaal is leidend, de werklijst-sheet vervalt; de klantstand uit de plekken; Dennie: "bouw" | `voortgang/routes.mjs:35-37`; `migraties/1430-klantstand-en-zicht.sql:1-2` |
| 15 december 2026 | Dennie | gevraagd | "care plus versies en afloop datum en slc dus in onze portal" | `licentie/licentie.mjs:14`; `migraties/1470-licenties-overzicht.sql:1`; `CLAUDE.md` (Licenties in het portaal en offerte zonder PO) |
| 15 december 2026 | Dennie | besluit | Add-on-SLC's inlezen: koos "1" | `migraties/1490-licentie-addon-slc.sql:1` |
| 15 december 2026 | Dennie | besluit | De afloopmail: "1 alleen naar mij" | `licentie/licentie.mjs:314`; `migraties/1495-licentie-mail.sql:1` |
| 15 december 2026 | Dennie | besluit | "dat is geen ticket, dat is per project een mail" en "Ja, regel het": de Care-melding vult de licentielijst | `licentie/licentie.mjs:426`; `migraties/1500-licentie-care-melding.sql:1-2` |
| 15 december 2026 | Dennie | besluit | De eenmalige import van licenties uit de Milestone-export: "Ja, zet erin" | `scripts/licentie-import.mjs:2` |
| `[onbekend]` | Dennie | open | De DKIM-controle aanzetten is Dennies keuze (punt 293) | `licentie/licentie.mjs:213` |
| 20 december 2026 | `[onbekend]` | waarneming | Verbeterpunt 3: elke nieuwe code begon weer bij nul; nu 10 foute codes in 24 uur over alle codes | `oplevering/akkoord.mjs:10-11`; `oplevering/toets.mjs:295` |
