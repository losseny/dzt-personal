# Regels en ketens: herkomst

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | Dennie | besluit | Besluit D: de ketens zijn nuttig om de volgende stap te weten; Notion blijft de bron, Command toont per keten de volgende stap | `docs/module-ketens-opdracht.md:16-18` |
| 14 oktober 2026 | Dennie | besluit | Begin met fase 5, de ketens | `docs/module-ketens-opdracht.md:11` |
| 14 oktober 2026 | Dennie | besluit | Afvinken en rechten per AI-medewerker (`kantoor_recht`, migratie 301) | `docs/module-ketens-opdracht.md:34-44`, `migraties/301-ketens.sql:1` |
| 14 oktober 2026 | Dennie | besluit | Pak op vanuit mail; een keten ontstaat alleen op zijn klik | `docs/module-ketens-opdracht.md:46-48`, `migraties/302-keten-mail.sql:1` |
| 15 oktober 2026 | Dennie | besluit | Plan dit: ketens zijn alleen handig als er ook een taak gedaan kan worden, zoals een dag inplannen; alleen een voorstel en een mailconcept | `ketens/plan.mjs:2-4` |
| 15 oktober 2026 | Dennie | besluit | Wie hij kan sturen bij Plan dit (namen niet overgenomen) | `ketens/plan.mjs:9-10` |
| 15 oktober 2026 | Dennie | besluit | Optie A: Klaar in DZT Mail zet de todo op Done; een verstuurd antwoord zet de stap Beantwoorden op Te bevestigen | `ketens/mailsync.mjs:2-3`, `migraties/303-mail-sync.sql:1-3` |
| 15 oktober 2026 | Dennie | besluit | Eén schrijver per veld: de ketenstatus alleen door DZT Uren (review T-07) | `CLAUDE.md:825-831` (sectie "Eén schrijver per veld") |
| 15 oktober 2026 | [onbekend] | waarneming | Review: geen huidige stap stil afvinken klopt niet; eerst Maak huidig | `ketens/schrijf.mjs:34-35` |
| 16 oktober 2026 | Dennie | besluit | Ja op een nieuwe stap via het Kantoor; Ja op maak huidig en vink af | `ketens/schrijf.mjs:23-24`, `ketens/schrijf.mjs:208` |
| 16 oktober 2026 | Dennie | besluit | Ketenstap vanzelf: wachtstap naar Te bevestigen bij een antwoord van buiten en een keten zonder huidige stap krijgt de volgende stap, nooit vanzelf Klaar | `migraties/304-keten-vanzelf.sql:1-3`, `ketens/mailsync.mjs:142-146` |
| 16 oktober 2026 | [onbekend] | waarneming | Review: beantwoord telt alleen als de afzender een antwoord kreeg; doorsturen naar een collega telde eerst ook | `ketens/mailsync.mjs:93-94` |
| 21 oktober 2026 | [onbekend] | waarneming | Datacheck: Open toont hoe lang de klant in het gesprek van een keten wacht | `ketens/routes.mjs:115-116` |
| 23 oktober 2026 | Dennie | besluit | Een offerte-todo is in behandeling tot er akkoord of een afwijzing is | `ketens/mailsync.mjs:41-42` |
| 29 oktober 2026 | Dennie | gevraagd | Een tool om als-dan-werkstromen te bouwen (n8n namaken) | `regels/kern.mjs:2`, `CLAUDE.md:1870` (sectie "DZT Regels") |
| 29 oktober 2026 | Dennie | besluit | Claude zet de werkstromen erin; een regel doet alleen een voorstel of een melding; alleen hij en Claude bouwen regels; het hoeft niet in de app te staan | `regels/kern.mjs:2-3`, `CLAUDE.md:1870-1872`, `migraties/1042-regels.sql:1` |
| 29 oktober 2026 | [onbekend] | waarneming | Review: hysterese van 24 uur bij heropenen; een kapotte definitie sluit niets; de agent krijgt geen signalen | `regels/routes.mjs:77`, `regels/routes.mjs:88-89`, `CLAUDE.md:1887-1889` |
| 30 oktober 2026 | [onbekend] | regel | Trigger `model_faalt` na de systeemreview van 29 oktober; `fout_behalve_soort` in `achtergrond_rood` | `regels/kern.mjs:28`, `regels/kern.mjs:41`, `CLAUDE.md:1890-1896` |
| 5 november 2026 | [onbekend] | regel | Trigger `care_moment` voor de Care-reis (migratie 1134) | `regels/kern.mjs:73` |
| 12 november 2026 | [onbekend] | regel | Trigger `order_blokkade` | `regels/kern.mjs:123` |
| 18 november 2026 | Dennie | besluit | Notion zo snel mogelijk stoppen; Ja op fase 4: ketens in PostgreSQL, eerst één op één | `migraties/1217-ketens-postgres.sql:1-2`, `CLAUDE.md:1969-1970` |
| 18 november 2026 | [onbekend] | regel | Afgevinkte stappen lezen via de route in plaats van Notion (`ketenstappen_lezen`) | `ketens/routes.mjs:102` |
| 18 november 2026 | [onbekend] | regel | De stand van het Care-rapport bij een Health Check-moment | `regels/routes.mjs:30`, `regels/kern.mjs:155` |
| 19 november 2026 | [onbekend] | regel | Signaal bij akkoord op een Care-offerte zonder contract | `regels/routes.mjs:35` |
| 26 november 2026 | Dennie | besluit | Factureren na een getekende pakbon klaarzetten, op het voorstel "Ja, bouw beide" | `regels/kern.mjs:83-84` |
| 30 november 2026 | [onbekend] | regel | Notion eruit fase 1: met `ketens.postgres` een plaatshouder als sleutel | `server.mjs:1732-1733` |
| 4 december 2026 | Dennie | besluit | Inkoopfacturen zijn geen taken en worden pas een taak als de vervaldatum nadert | `regels/kern.mjs:93-94` |
| 15 december 2026 | Dennie | besluit | Care Plus-versies, einddatum en slc in het portaal; trigger `licentie_verloopt` | `regels/kern.mjs:108` |
| 20 december 2026 | [onbekend] | waarneming | Verbeterpunt 1: de regelronde faalde sinds 15 december 2026 op de CHECK van `link`; migratie 1640 laat adressen op het portaal toe | `migraties/1640-regel-link-https.sql:1-4`, `regels/toets.mjs:147-148` |
