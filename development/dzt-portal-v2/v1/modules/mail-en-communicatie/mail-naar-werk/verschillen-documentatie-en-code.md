# Mail naar werk: verschillen tussen documentatie en code

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `mail/projectlog-regel.mjs:3-4` en `migraties/1358-mail-projectlog.sql:3`: alleen de eigenaar ziet de regel, "tot hij het gesprek deelt (M2)" | Geen code gevonden die `alleen_eigenaar` weer uitzet; de kolom wordt alleen bij het schrijven op true gezet en bij het lezen gefilterd (`mail/projectlog-regel.mjs:54-55`, `mail/projectvoorstel.mjs:83-84`, `werk/projectlog.mjs:32`, `werk/projecten.mjs:403`) |
| Commentaar `mail/planblok.mjs:17-19` en `mail/planblok.mjs:36`: de duur leert van "zijn eigen aanpassingen" | De vraag leest de laatste 40 aanpassingen zonder filter op persoon (`mail/planblok.mjs:400-401`) |
| `docs/voorstel-doorzetten-inplannen.md:64`: het blok telt mee voor "de vier per dag" | `MAX_PER_DAG = 2` (`mail/planblok.mjs:33`); het commentaar zegt dat het eerst vier was (`mail/planblok.mjs:13`) |
| `docs/voorstel-doorzetten-inplannen.md:69`: een duurkeuze van 15, 30, 60 of 240 minuten | Ook 120 minuten (`mail/planblok.mjs:441`) |
| `docs/voorstel-doorzetten-inplannen.md:80`: `GET /api/v1/werkblok?zaak=&duur=` | De route leest `thread`, `todo`, `stap`, `duur` en `gmail` (`mail/routes.mjs:662`); een leerstuk (`stuk`) komt alleen via de route van Groei (`server.mjs:1010`, `mail/planblok.mjs:443-445`) |
| `CLAUDE.md:3623`: `node mail/mailronde.mjs stand|schaduw|uit|vergelijk` | Ook `aan` en `nu` (`mail/mailronde.mjs:273`, `mail/mailronde.mjs:279`, `mail/mailronde.mjs:282`) |
| Commentaar `mail/mailronde.mjs:13` en `CLAUDE.md:3623-3624`: een sessie zet de ronde niet zelf aan; aan alleen op zijn Ja | De opdrachtregel `aan` zet de flag zonder controle; alleen een tekst op het scherm zegt het (`mail/mailronde.mjs:279`) |
| `mail/koppelregel.mjs:1`, `migraties/1345-mail-koppelregel.sql:1`: keuze M1 in de root-`CLAUDE.md`, sectie "Mail aan projecten" | Die sectie staat niet in de `CLAUDE.md` van de repo (gezocht op "Mail aan projecten"); de root-`CLAUDE.md` ligt buiten de repo `[alleen documentatie]` |
| Commentaar `werk/scherm.js:1912` en `werk/scherm.js:1941`: Uit mail alleen voor de eigenaar | De keuze staat er voor wie `command` heeft en geen partner is (`werk/scherm.js:1941`); de route geeft 404 aan ieder ander dan de eigenaar (`mail/mailronde.mjs:239`) |
| Commentaar `mail/todo-db.mjs:10-11`: alleen de filters die de code gebruikt | `importTodos` stuurt een filter op `last_edited_time` dat `past` niet kent; dat gaat naar de echte Notion, niet naar de tabel (`mail/todo-db.mjs:118-119`, `mail/todo-db.mjs:148`) |

Niet als verschil gevonden in de gelezen secties: het ritme, het filter, het ontdubbelen, het project en het wegschrijven van de mailronde (`CLAUDE.md:3606-3627`) en de beschrijving van Kleine to-do's in PostgreSQL (`CLAUDE.md:2010-2025`) komen overeen met de code. De regel over het werkblok bij een klant-, trainings- of reisdag (`CLAUDE.md:1285-1288`) komt overeen met `mail/planblok.mjs:278-283` en `mail/planblok.mjs:511`.
