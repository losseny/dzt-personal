# Samenwerking: koppelingen

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| uitrol-en-bewaking | `scripts/codex.mjs` voert de aanvraag, de review, het publiceren, het terugdraaien en de schakelaar uit; het gebruikt `alleenFrontend` en `inVenster` van deze module. Het npm-script `codex` wijst ernaar. Het productieslot waar `AGENTS.md` naar verwijst staat in `productieslot.mjs` | `scripts/codex.mjs:13`, `package.json:103`, `productieslot.mjs:7` |
| server | `server.mjs` hangt de twee routefabrieken in, laat de paden toe per host en per rol, zet `ik.access` en houdt `/api/releases` buiten de bon | `server.mjs:103`, `server.mjs:128`, `server.mjs:932`, `server.mjs:1024`, `server.mjs:282`, `server.mjs:328`, `server.mjs:1116`, `server.mjs:1595` |
| server (`hulp.mjs`) | `audit`, `eis`, `isId`, `vlag`, `inKring` en `klantInTekst` | `codex/publicatie.mjs:10`, `releases/releases.mjs:9`, `hulp.mjs:9-33` |
| identiteit | De eigenaar wordt herkend met `isFitEigenaar` (het recht `cc.eigenaar` en het adres van de eigenaar); de Access-identiteit komt uit de server | `server.mjs:932`, `fit/routes.mjs:17`, `server.mjs:1595` |
| home | Het blok Codex wil publiceren staat in het scherm Feedback van het portaal | `portaal/portaal.js:1580-1597`, `portaal/portaal.js:2789` |
| zoeken-en-inbox | `inbox/inbox.js` toont het venster Wat is er nieuw en de versieknop onder de inbox, in elke pagina die het laadt | `inbox/inbox.js:336-338`, `inbox/inbox.js:360-408` |
| kantoor-hulp | De feedbackronde schrijft een release note bij een opgeloste melding; de lijst van meldingen leest de versie uit `release`; migratie 1199 voegt `feedback.uitvoer_op` toe; de toets van releases dekt ook de voortgang van feedback | `kantoor/feedback-claude.mjs:79-83`, `kantoor/feedback.mjs:153`, `migraties/1199-releases.sql:25`, `releases/toets.mjs:69-91` |
| learning | `GET /api/releases` leest `feedback` binnen `inLearning` vanwege de rijbeveiliging | `releases/releases.mjs:10`, `releases/releases.mjs:23` |
| klanten | `klantInTekst` leest de tabel `klant` | `hulp.mjs:28` |
| toetsen-en-poorten | Beide toetsen staan in de keten; `bouwpoort.json` noemt `codex/toets.mjs`; de hoofdtoets dekt de rechten van `codexpublicatie` | `package.json:18`, `bouwpoort.json:12`, `toets.mjs:253-256` |
| datamodel | De migraties 1199 en 1506 en de terugmigratie van 1199 | `migraties/1199-releases.sql`, `migraties/1506-codex-publicatie.sql`, `migraties/terug/1199-releases.sql` |
| alle modules | `CLAUDE.md` en `docs/` zijn de bron voor herkomst en bedoeling van de andere modules: zie [documentatie/claude-md-secties.md](documentatie/claude-md-secties.md) en [documentatie/docs-overzicht.md](documentatie/docs-overzicht.md) | |

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| `git` in de worktree en in de productiemap (lezen, `merge`, `revert`) | door het script op de server | `scripts/codex.mjs:16`, `scripts/codex.mjs:76`, `scripts/codex.mjs:79`, `scripts/codex.mjs:90` |
| `npm run toets` in de worktree | door het script | `scripts/codex.mjs:72` |
| De lokale server op `127.0.0.1:8096` (`/api/health`, `/portaal.js`) | het script vraagt op | `scripts/codex.mjs:28-29` |
| De repository `dzt-style` | buiten deze repo; volgens `AGENTS.md:74-81` de bron van `dzt-app.css` | `[alleen documentatie]` |
| Cloudflare Access | de goedkeuring telt alleen met een Access-identiteit | `server.mjs:1595` |

De module roept geen dienst buiten de server aan `[gecontroleerd]`: in `codex/publicatie.mjs`, `releases/releases.mjs` en `releases/release.mjs` staat geen `fetch`.

## Claude (MCP)

| Tool | Wat | Vindplaats |
|---|---|---|
| `wat_is_nieuw` (team-MCP, groep `portaal`; module uren-mcp) | Leest `GET /api/releases` voor de ingelogde collega en geeft de versie, de nieuwe notes en de laatste tien | `urenmcp/mcp.mjs:506-511`, `urenmcp/mcp.mjs:1454-1457` |

Voor de publicatieroute is er geen MCP-tool; de route weigert het agent-account (`codex/publicatie.mjs:26`).
