# Werknemers en locatie: koppelingen

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| server | De ingangen vóór de identiteit, `csrf`, `lees`, de routes in de router, `EIGENAAR`, `STATISCH`, de hostcontroles | `server.mjs:1071-1073`, `server.mjs:1083-1085`, `server.mjs:1197`, `server.mjs:1424-1444` |
| server | `eis` en `vlag` uit `hulp.mjs` | `werknemers/kern.mjs:7`, `werknemers/routes.mjs:11`, `locatie/kern.mjs:9`, `locatie/herinnering.mjs:14` |
| prive (Fit) | `isFitEigenaar` als controle op de eigenaar | `werknemers/routes.mjs:12`, `locatie/routes.mjs:11`, `fit/routes.mjs:17` |
| vandaag-en-dag | `dagVan` en `plusDagen` uit `agenda.mjs`; `naarTodo` uit `vandaag/todo.mjs` | `locatie/kern.mjs:10`, `locatie/herinnering.mjs:16` |
| mail-naar-werk | `WERKDAG` en `feestdag` uit `mail/planblok.mjs`; de tabel `todo` en de flag `todo.postgres` | `locatie/kern.mjs:11`, `locatie/herinnering.mjs:37`, `locatie/herinnering.mjs:41` |
| achtergrond-en-ai | `stuurPush`, `commandLink` en `werkStil` uit `push.mjs`; de regels `ai-meting` van `meetRegel`; `elke` en `SOORT` | `locatie/herinnering.mjs:15`, `achtergrond.mjs:44`, `achtergrond.mjs:99` |
| zoeken-en-inbox | De tabel `inbox` voor het belletje | `werknemers/routes.mjs:118-122` |
| home | Het scherm Werknemers staat in `portaal/portaal.js` en de kaart AI-werknemers in Instellingen | `portaal/portaal.js:1764-1852`, `portaal/portaal.js:1938`, `portaal/portaal.js:2801` |
| schil | Het menu Werknemers onder Team, met icoon | `dzt-schil.js:686-687`, `dzt-schil.js:857` |
| command | De kop van Vandaag, Wat nu, `NIET_LOKAAL`, `isEigenaar`, de stijl in `index.html` en `VOORAF` in `sw.js` | `app.js:7348`, `app.js:7870`, `app.js:8390`, `app.js:5088`, `app.js:3124`, `index.html:425-432`, `index.html:1884`, `sw.js:12` |
| uitrol-en-bewaking | De scripts `scripts/werknemers.mjs` en `scripts/locatie.mjs`; de back-up zonder de stand; de naam van het serverlog | `scripts/werknemers.mjs`, `scripts/locatie.mjs`, `backup.mjs:28`, `herstart.mjs:55` |

## Wat andere modules van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| achtergrond-en-ai | `inRust` in `werkStil` en `pushRonde` | `push.mjs:13`, `push.mjs:107`, `push.mjs:120` |
| notities, mail-weging-en-concepten, kantoor-hulp, kantoor-motor, vandaag-en-dag (meldingen), declaraties | `werkStil` en daarmee de rust | `notitie-dossier.mjs:240`, `mail/stil.mjs:173`, `kantoor/dossier.mjs:50`, `kantoor/motor.mjs:1172`, `meldingen/bundel.mjs:194`, `declaraties/bundel.mjs:129` |
| vandaag-en-dag | `huidigeStand` in `POST /api/naarhuis` | `dag/routes.mjs:30`, `dag/routes.mjs:1057-1063` |
| profiel-en-team | `huidig` voor wie er op kantoor is op het kantoorscherm; het teambord via het kantoorscherm; het commentaar van Wie is waar | `kantoorscherm/routes.mjs:24`, `kantoorscherm/routes.mjs:74-81`, `teambord/routes.mjs:6`, `wieiswaar/routes.mjs:10` |
| verslag-en-opnames, gedeeld-uit-whatsapp, rinkel, project-documenten | `sleutelHash` uit `locatie/kern.mjs` voor hun eigen sleutels | `idee/routes.mjs:19`, `stemnotitie/routes.mjs:12`, `deel/routes.mjs:17`, `rinkel/routes.mjs:9`, `neryx/doc.mjs:13` |
| mail-naar-werk of vandaag-en-dag | Het veld `Bij aankomst` = `Kantoor` op een to-do, dat de herinnering leest | `vandaag/todo.mjs:45` |

## Extern

| Partij | Wat erheen gaat en wat terugkomt | Vindplaats |
|---|---|---|
| Claude Code (op de werkplek) | Levert de gebeurtenissen aan de hook via stdin en de bestanden in `~/.claude/sessions` | `werknemers/hook.mjs:24-33`, `werknemers/hook.mjs:77-79` |
| claude.ai | De link Open sessie naar `https://claude.ai/code/<id>` | `portaal/portaal.js:1817` |
| Cloudflare Access | Een service token in de koppen van het sein van een andere werkplek; voor het seintje volgens de documentatie ook (`CLAUDE.md:1106`, `[alleen documentatie]`) | `werknemers/hook.mjs:93` |
| Web Push (via `push.mjs`) | De melding bij aankomst op kantoor naar de toestellen van de eigenaar | `locatie/herinnering.mjs:56-57` |
| Git (op de werkplek) | De naam van de branch | `werknemers/hook.mjs:36` |

## Claude (MCP)

Geen MCP-tools van deze module gevonden.
