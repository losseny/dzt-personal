# Verlof: herkomst

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 19 december 2026 | Dennie | gevraagd | "zorg dat je in het portaal je vakantiedagen kan opnemen, vrije uren kan boeken, overwerk kan aangeven (alles boven 5 uur per week is overwerk) en dat alles in 1 overzicht komt voor de werknemer met geschiedenis, ingepland, aantal dagen nog over, overuren etc" | `migraties/1550-verlof.sql:1-3` |
| 19 december 2026 | Dennie | besluit | Op vier keuzes "volgens advies": de eerste 5 uur boven het contract zitten in het salaris; goedkeuren en afwijzen alleen de eigenaar; overuren worden saldo tijd-voor-tijd, niet uitbetaald; verlofrecht het wettelijk minimum, per medewerker aan te passen in HR | `migraties/1550-verlof.sql:3-7`; `verlof/routes.mjs:6-9` |
| 19 december 2026 | niet genoemd | regel | Een regel, geen AI; er gaat niets naar buiten; in de audit alleen id's en de stand | `migraties/1550-verlof.sql:3`, `migraties/1550-verlof.sql:8`; `verlof/routes.mjs:2-3` |
| 19 december 2026 | Dennie | besluit | Eerst alleen voor de eigenaar aan; het team pas op zijn Ja (`verlof.team`) | `migraties/1550-verlof.sql:54-55`; `verlof/routes.mjs:11`; `verlof/beheer.mjs:3`; `docs/overdracht/2026-12-19-verlof.md:8` |
| 19 december 2026 | Claude | waarneming | Overdracht: schermen functioneel en sober, graag een visuele review; open: de tegels compacter op de telefoon en een kalenderblik voor ingepland verlof | `docs/overdracht/2026-12-19-verlof.md:10-15`; `urenapp/urenapp.js:1512` ("Functioneel; Codex werkt het af") |
| 19 december 2026 | Dennie | gevraagd | De jaarkiezer en het verlof op Mijn week, gebouwd door Claude op zijn vraag | `docs/overdracht/2026-12-19-verlof.md:14` |
| 19 december 2026 | niet genoemd | regel | Een dag = contracturen / 5; een contract van vier dagen telt dan een dag te kort; "een veld werkdagen in HR als dat speelt" | `verlof/routes.mjs:30-31` |
| 19 december 2026 | niet genoemd | regel | De grenzen staan in een `CLAUDE.md` buiten de repo onder "Verlof, vrije uren en overwerk in het portaal" | `verlof/routes.mjs:2`; `CLAUDE.md` (Verlof, vrije uren en overwerk, regel 3849) |
| 19 december 2026 | niet genoemd | regel | Weekdoel min het goedgekeurde verlof: "wie twee dagen vrij is, hoeft geen 40 uur te schrijven. Alleen de weergave." | `urenapp/urenapp.js:557` |
| 19 december 2026 | niet genoemd | regel | Wie vrij is krijgt geen herinnering bij een lege dag | `urenapp/herinnering.mjs:24` |
