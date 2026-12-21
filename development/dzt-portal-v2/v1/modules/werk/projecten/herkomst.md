# Projecten: herkomst

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten alleen zoals ze in de bron staan. Plannen in `plannen/` waar de code naar verwijst, staan buiten de repo en zijn niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 29 oktober 2026 | Dennie | besluit | Projecten P1 rijdt mee in de Werk-migratie: "P1 nu mee in de Werk-migratie" | `migraties/1020-werk.sql:5-6` |
| 29 oktober 2026 | Dennie | besluit | P2: overzicht, projectpagina, leider, streefdatum, on hold, afronden en fases; alles op de eigen klik van het team; het systeem zet nooit een fase af en rondt nooit af (besluit 3) | `werk/projecten.mjs:2-5` |
| 30 oktober 2026 | Dennie | gezegd | "Projecten is erg summier. je wilt minimal zoiets met kaarten per project en dan in dat project fases en taken die gedaan moeten worden." | `migraties/1054-projecttaken.sql:1-2`; `werk/scherm.js:1723` |
| 30 oktober 2026 | Dennie | besluit | Projectsoort met vaste fases en standaardstappen, AI erbij op een klik: "dat ik kan selecteren watvoor project het is (zodat de fases alvast goed staan en de standaard procedures buiten AI)", "Ja, volgens advies" | `migraties/1046-projectsoort.sql:1-4`; `werk/kern.mjs:160-161`; `werk/aanvulling.mjs:2-3` |
| 30 oktober 2026 | Dennie | besluit | Projecttaken los van Linear en gedeeld met Notion: "alle projecttaken komen in Notion. En de SQL database", "we moeten dat helemaal los van lineair trekken", "de laatste wijziging wint" | `werk/projecttaken.mjs:2-3`; `migraties/1055-projecttaken-notion.sql:1-2` |
| 30 oktober 2026 | Dennie | gevraagd | "kunnen slepen van de kaarten naar de juiste fases" | `werk/scherm.js:1757` |
| 31 oktober 2026 | Dennie | gevraagd | Opmerkingen en escaleren bij een projecttaak (citaat in de bron, met een collega bij naam), daarna "Ok bouw maar" | `migraties/1057-projecttaak-opmerking.sql:1-3` |
| 31 oktober 2026 | Dennie | gezegd | Taken op deadline: "welke prio iets heeft, of het bij ons ligt of bij de klant, of het een deadline heeft of het ergens door geblokkeerd wordt" | `werk/projecten.mjs:305-306` |
| 5 november 2026 | Dennie | gezegd | "het zou zo mooi zijn als we hier templates van hebben" (Bewaar als template) | `werk/projecten.mjs:683` |
| 5 november 2026 | Dennie | gezegd | Handleidingen bij een taak zonder AI: "hoeft AI niet eens te doen. If failover en hot dan artikel over hoe je dat installeert" | `werk/projecten.mjs:948-949` |
| 5 november 2026 | Dennie | gevraagd | Het taakvenster slaat vanzelf op: "auto save als je iets aanpast ..." | `werk/scherm.js:4263` |
| 6 november 2026 | Dennie | besluit | Nieuw project vanuit Projecten: "projecten willen we niet via klant en dan project. Maar wel als je project aanmaakt dattie bij de klant komt" | `werk/projecten.mjs:467-468` |
| 8 november 2026 | Dennie | besluit | De rol partner: "Ja partner rol met project portaal" (de eerste partner staat bij naam in de bron; namen niet overgenomen) | `migraties/1139-partner.sql:1-4`; `server.mjs:338-340` |
| 10 november 2026 | Dennie | gevraagd | Projectnotities die het portaal verwerkt ("ik wil graag notities kunnen ingeven en dat het programma het dan verwerkt in de rest van het portaal ...") | `migraties/1148-projectnotitie.sql:1-4`; `werk/projectnotitie.mjs:1-4` |
| 10 november 2026 | Dennie | gevraagd | Meetings bij een project met geschiedenis in de notities en een meetingverslag exporteren | `werk/projectnotitie.mjs:159-161`; `werk/meetingrapport.mjs:1` |
| 10 november 2026 | Dennie | gevraagd | "een presentatie mode voor de klant waar de punten inzitten die we moeten bespreken" | `werk/scherm.js:3463` |
| 10 november 2026 | Dennie | besluit | Fase A: de projectstap is de enige projecttaak; "Ja, start fase A" | `migraties/1151-projectstap-enige-taak.sql:1-4` |
| 13 november 2026 | Dennie | besluit | Feedback op projecttaken (wacht-tekst, tags, eigen nummer): "alle volgens advies" | `migraties/1164-projectstap-nummer-wacht-tags.sql:1-3` |
| 13 november 2026 | Edwin, Dennie | gevraagd, besluit | "Lijst van afspraken" (melding 16); Dennie: "klantennotities is prima. Mijn privé-notities niet" | `werk/projecten.mjs:423-424` |
| 16 november 2026 | Dennie | besluit | Projecttaken van buiten inlezen met bron en `extern_id` en een eigenaar zonder account ("Taken per project wil ik voortaan in de Command Center hebben ...") | `migraties/1175-projecttaak-extern.sql:1-3` |
| 17 november 2026 | Edwin, Dennie | gezegd, besluit | Wacht op taken: Edwin "Het is geen 'blokkade' maar een stap in een workflow"; Dennie "Ja alleen voor projectleiders en mij"; vanzelf verder op Edwins vraag | `werk/projecten.mjs:185-186`, `werk/projecten.mjs:201-202` |
| 17 november 2026 | Dennie | besluit | Verwijderen alleen de eigenaar: "alles verwijderen ... kan niemand anders dan ik" | `werk/projecten.mjs:933`; `werk/projecten.mjs:636` |
| 17 november 2026 | `[onbekend]` | besluit | Het projectlog als eigen plek, altijd intern, alleen toevoegen (pakket 2) | `werk/projectlog.mjs:1-4`; `migraties/1192-projectlog.sql:1-4` |
| 19 november 2026 | Dennie | gevraagd | De projectpagina opruimen: "veel knoppen en teksten, maak overzicht"; "Standaard ff altijd alle fases inklappen" | `werk/scherm.js:2149`, `werk/scherm.js:2206`; `CLAUDE.md` (De projectpagina opgeruimd) |
| 19 november 2026 | Edwin, Dennie | gevraagd | PDF delen in Mijn DZT ("een vrije ruimte waar we PDFs kunnen delen ..."); Overzicht voor de klant (melding 23, Dennie: "Ok b") | `werk/projecten.mjs:532`; `werk/scherm.js:201` |
| 20 november 2026 | Dennie | besluit | Een uitvoerder naast de projectleider: "En ja" | `migraties/1231-project-uitvoerder.sql:1-2` |
| 20 november 2026 | Edwin, Dennie | gevraagd | Extra werk en gebeurtenissen in het logboek met een keuze voor het opleverrapport (feedback 25) | `migraties/1241-projectlog-rapport.sql:1-3` |
| 20 november 2026 | Edwin, Dennie | gevraagd | Projectsoort tender met een fase tendertaken en een percentage | `werk/kern.mjs:179-181`; `migraties/1262-projectsoort-tender.sql:1-2` |
| 21 november 2026 | Dennie | besluit | Offertes op de projectpagina voor het team: "Ja, zonder bedragen" | `werk/projecten.mjs:355-356` |
| 22 november 2026 | Dennie | besluit | Eén kaart, nooit twee projecten voor dezelfde opdracht ("Meerdere kaarten voor tzelfde project, dat moet dus niet"); samenvoegen alleen Dennie (keuze K4) | `werk/dubbel.mjs:1-2`; `werk/projecten.mjs:568` |
| 2 december 2026 | Dennie | besluit | Uitvoering uit de agenda: "Zeker = zelf, twijfel = vraag", "Ja, als het zeker is", "Jij alles, team eigen projecten"; begint in de schaduw, aan pas op zijn Ja | `werk/projectauto.mjs:2-4`; `migraties/1331-project-auto.sql:1-2`, `migraties/1331-project-auto.sql:25-26` |
| 2 december 2026 | Dennie | gevraagd | "notities bewerkbaar maken?" | `werk/projectnotitie.mjs:217` |
| 4 december 2026 | Dennie | gevraagd | Mail die aan het project hangt zichtbaar op de projectpagina; PM toevoegen op de kaart | `werk/projecten.mjs:405-406`; `werk/scherm.js:1994` |
| 14 december 2026 | Dennie | besluit | Een taak naar een ander project kunnen verplaatsen ("wij bouwen die koppeling zelf, dus bouw het zo, dat je het wel kan"; de aanleiding noemt een klant, niet overgenomen) | `werk/projecten.mjs:890-892` |
| 14 december 2026 | Dennie | besluit | Bij soort levering tellen geen datum en geen uitvoerder niet in de standregel: "eens met jouw suggesties" | `werk/projectauto.mjs:186-187` |
| 15 december 2026 | Dennie | besluit | De vorm van vijf weken: "ok doe maar, maar subtiel" | `werk/projectauto.mjs:207` |
| 18 december 2026 | `[onbekend]` | waarneming | Uren op een taak (melding 36) | `werk/projecten.mjs:969` |
| 20 december 2026 | `[onbekend]` | regel | De notitieronde wordt door de route gewekt; de tik ging van 15 s naar 2 minuten | `werk/projectnotitie.mjs:145`; `server.mjs:2298-2299` |

**Verplaatst (21 december 2026):** de regel van 15 november 2026 over Vraag update en de overdracht (Dennie, besluit: *"Rond de uitfasering van Linear voor DZT Service zelfstandig af"*; de schakelaar van de overdracht aan op zijn opdracht; `migraties/1168-service-los.sql:1-2`, `migraties/1168-service-los.sql:68`, `werk/overleg.mjs:2`) hoort met `werk/overleg.mjs` sinds het besluit van Losseny van 21 december 2026 bij Service; zie [herkomst van Service](../service/herkomst.md).
