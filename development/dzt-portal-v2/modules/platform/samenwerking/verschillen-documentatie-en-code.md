# Samenwerking: verschillen tussen documentatie en code

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alleen wat over deze module zelf gaat. Verschillen in de secties van `CLAUDE.md` over andere modules horen bij die modules.

| Nr | Wat de documentatie zegt | Wat de code doet | Vindplaatsen |
|---|---|---|---|
| 1 | Bij een POST is `Idempotency-Key` verplicht, behalve bij `/api/fit` en `/api/urenvoorbeeld` | De lijst `ZONDER_BON` bevat meer paden, waaronder `/api/releases`; `POST /api/releases` werkt dus zonder sleutel | `CLAUDE.md:164`; `server.mjs:1116`, `server.mjs:1137` |
| 2 | De kop spreekt van twee uitrolmomenten per dag en verderop staat "de twee momenten" en "De twee tijden" | De tekst eronder en de code kennen drie momenten | `CLAUDE.md:82`, `CLAUDE.md:86`, `CLAUDE.md:88`; `CLAUDE.md:83`, `codex/publicatie.mjs:18` |
| 3 | In de tabel `codex_publicatie` staan alleen id's, hashes, paden en standen | De tabel heeft ook `titel` (vrije tekst tot 120 tekens) en `reden` (tot 200 tekens) | `AGENTS.md:116-117`, `migraties/1506-codex-publicatie.sql:5`, `scripts/codex.mjs:9-10`; `migraties/1506-codex-publicatie.sql:12`, `migraties/1506-codex-publicatie.sql:16` |
| 4 | `GET /api/releases`: "Alleen de eigen kring" | De versie gaat naar iedere ingelogde gebruiker behalve het agent-account; alleen de notes zijn beperkt tot de kring | `releases/releases.mjs:5-6`; `releases/releases.mjs:19-21`, `releases/toets.mjs:46-51` |
| 5 | `GET /api/codexpublicatie`: het commentaar noemt wat op de eigenaar wacht met daarnaast "de laatste twintig" | Eén lijst van hooguit twintig rijen in totaal, met de wachtende vooraan | `codex/publicatie.mjs:28`; `codex/publicatie.mjs:32` |
| 6 | De feedbackronde schrijft de note vanzelf bij `zet <id> opgelost` | `zet` schrijft de note alleen als er ook een commit is meegegeven; weigert `nieuweRelease`, dan komt er geen note | `CLAUDE.md:95-96`; `kantoor/feedback-claude.mjs:79-81` |
| 7 | Release notes schrijven kan "Alleen lokaal, met de eigenaarsrol" | Het script opent de database met de eigenaarsrol; een controle op lokaal staat niet in `releases/release.mjs` | `releases/release.mjs:3`; `releases/release.mjs:12` |

## Wat de documentatie niet noemt

- `CLAUDE.md` heeft geen sectie over de publicatieroute voor Codex; die staat alleen in `AGENTS.md:101-122`, `docs/FRONTEND_BACKEND_CONTRACT.md:146-151` en `docs/handboek/moduleoverzicht.md:93`.
- `docs/AI_COLLABORATION.md`, `docs/ARCHITECTURE.md` en `docs/CODEX_ONBOARDING.md` noemen de publicatieroute niet (zoeken op "publi" geeft niets). `docs/AI_COLLABORATION.md:15` en `docs/AI_COLLABORATION.md:79` zeggen dat Codex productie niet start of herstart en dat Claude of de eigenaar uitrolt; `AGENTS.md:28` noemt de publicatieroute als uitzondering.
- `docs/FRONTEND_BACKEND_CONTRACT.md` heeft geen paragraaf over `/api/releases`, terwijl `inbox/inbox.js:405` die route gebruikt.

## Nagekeken en gelijk

- De lijst van publiceerbare bestanden in `AGENTS.md:106-107` is gelijk aan `FRONTEND` (`codex/publicatie.mjs:14`).
- De vier stappen en de terugval in `AGENTS.md:105-118` komen overeen met `scripts/codex.mjs:36-92`.
- De paragraaf over `codexpublicatie` in het contract (`docs/FRONTEND_BACKEND_CONTRACT.md:146-151`) komt overeen met `codex/publicatie.mjs:29-46`.
- De opdracht in `CLAUDE.md:92-93` en `docs/handboek/uitrollen.md:124-126` is gelijk aan de opties in `releases/release.mjs:19-22`.
- "Geen rij = nog nooit: dan de releases van de laatste zeven dagen" (`migraties/1199-releases.sql:18`) is gelijk aan `releases/releases.mjs:25`.
