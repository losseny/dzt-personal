# Regels en ketens: verschillen tussen documentatie en code

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:1877-1879`: de triggers zijn `achtergrond_rood`, `model_faalt`, `push_verlopen` en `care_verloopt` | `TRIGGERS` heeft er negen: ook `care_moment`, `pakbon_getekend`, `inkoop_verval`, `licentie_verloopt` en `order_blokkade` (`regels/kern.mjs:26-139`). Die vijf staan wel elders in `CLAUDE.md` (bijvoorbeeld `CLAUDE.md:416`, `CLAUDE.md:3471`, `CLAUDE.md:3808`) |
| Kop van `regels/toets.mjs:1`: "de drie triggers" | De toets toetst meer triggers (`regels/toets.mjs:48`, `regels/toets.mjs:52`, `regels/toets.mjs:74`, `regels/toets.mjs:147-190`) |
| `CLAUDE.md:1894-1895`: model-faalt-periode geldt voor board-tips, groei-leren en groei-rapport | De regel noemt ook `mail-ronde` en `learning-week` (`regels/werkstromen.json:13`, `regels/werkstromen.json:20`) |
| Commentaar `regels/kern.mjs:4`: netwerk en database "doet ronde.mjs" | Er is geen `regels/ronde.mjs`; de ronde staat in `regels/routes.mjs:59-94` |
| Toelichting van `ketens.beantwoord` (`migraties/303-mail-sync.sql:6`) en commentaar `server.mjs:1818-1819`: een gesprek waarin de eigenaar als laatste schreef | Sinds 16 oktober 2026 telt alleen een antwoord aan de afzender, na zijn nieuwste bericht en zonder bounce erna (`ketens/mailsync.mjs:89-109`) |
| Toelichting van `ketens.wacht` (`migraties/304-keten-vanzelf.sql:5`): een wachtstap die de volgende stap is | De stap moet op Huidige stap staan en een Laatste beweging hebben (`ketens/mailsync.mjs:157`) |
| `CLAUDE.md:931`: aanzetten met `npm run ketens -- aan wacht|volgende` weigert zolang de CC-ketendetectie niet uit staat | `scripts/ketens.mjs:22` zet de flag zonder controle |
| `docs/module-ketens-opdracht.md:31`: een scherm Ketens onder Command Center | Op het portaal stuurt `#ketens` door naar `/` (`app.js:117`, `app.js:389-390`) |
| De zin van `inkoop-verval`: "over drie werkdagen (vijf dagen)" (`regels/werkstromen.json:60`) | De trigger telt kalenderdagen met `dagen: 5` (`regels/kern.mjs:94`, `regels/kern.mjs:100`, `regels/werkstromen.json:62`) |
| Commentaar `ketens/schrijf.mjs:2`, `migraties/302-keten-mail.sql:3` en de bevestiging in het scherm (`app.js:8441`): afvinken in Notion, Notion blijft de bron | Met `ketens.postgres` aan gaat afvinken naar `crm_pagina` (`ketens/ketens-db.mjs:31-61`) |
| `CLAUDE.md:1882` en `regels/kern.mjs:8-9`: de urgent-push met hooguit vijf per dag, stille uren en andere grenzen | Niet in deze module; `meldingen/bundel.mjs` is niet gelezen `[alleen documentatie]` |

Niet als verschil gevonden in de gelezen secties: de hysterese, de schaduw, de keuring van de definitie, de link-CHECK, Pak op, afvinken en de kleuren komen op de gelezen punten overeen met de code.
