# Achtergrondtaken

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: `elke('naam', interval, ronde)` in een `.mjs`-bestand dat geen toets is. De soort (regel of AI) komt uit de lijst `SOORT` in `achtergrond.mjs`. Het interval is de tekst uit de code (milliseconden), niet uitgerekend.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Aantal aanroepen van `elke`: **97** (93 namen). In `SOORT`: 88 namen.

| Taak | Soort | Interval (code) | Waar gestart |
|---|---|---|---|
| `agenda-automaat` | regel | `600_000` | `server.mjs:2386` |
| `ai-route` | regel | `10 * 60e3` | `server.mjs:1749` |
| `amex-fleur` | regel | `60 * 60e3` | `server.mjs:2028` |
| `amex-voorstel` | ai | `6 * 60 * 60e3` | `server.mjs:2020` |
| `backup` | regel | `60_000` | `server.mjs:2400` |
| `beveiliging` | regel | `30 * 60e3` | `server.mjs:2194` |
| `beveiliging-tekst` | ai | `30 * 60e3` | `server.mjs:2199` |
| `board-tips` | ai | `15 * 60e3` | `server.mjs:2256` |
| `bundel` | regel | `5 * 60e3` | `achtergrond.mjs:397` |
| `bundel` | regel | `5 * 60e3` | `server.mjs:2093` |
| `care-rapport` | regel | `3600e3` | `server.mjs:2186` |
| `care-rapport-tekst` | ai | `5 * 60e3` | `server.mjs:2200` |
| `care-reis` | regel | `3600e3` | `server.mjs:2176` |
| `conceptkopie-opruimen` | regel | `3600e3` | `server.mjs:2221` |
| `content` | ai | `60e3` | `server.mjs:2312` |
| `declaratie-bundel` | regel | `60 * 60e3` | `server.mjs:2010` |
| `deel` | ai | `2 * 60e3` | `server.mjs:2307` |
| `docmap` | regel | `10 * 60e3` | `server.mjs:1995` |
| `document-kopie` | regel | `5 * 60e3` | `server.mjs:1945` |
| `dossier-notion` | regel | `3600e3` | `server.mjs:2346` |
| `factuurmail` | regel | `300_000` | `server.mjs:2358` |
| `feedback-kijker` | regel | `15 * 60e3` | `server.mjs:2227` |
| `fit-agenda` | regel | `30 * 60_000` | `server.mjs:2053` |
| `fit-coach` | regel | `60_000` | `server.mjs:2052` |
| `gat` | [onbekend] | `60e3` | `achtergrond.mjs:475` |
| `gewekt` | [onbekend] | `60e3` | `achtergrond.mjs:439` |
| `github` | regel | `3600e3` | `server.mjs:2409` |
| `groei-leren` | ai | `30 * 60e3` | `server.mjs:2242` |
| `groei-rapport` | ai | `15 * 60e3` | `achtergrond.mjs:409` |
| `groei-rapport` | ai | `15 * 60e3` | `server.mjs:2249` |
| `handtekening` | regel | `24 * 3600e3` | `server.mjs:2271` |
| `harvest-facturen` | regel | `10 * 60e3` | `server.mjs:1986` |
| `idee` | ai | `2 * 60e3` | `server.mjs:2291` |
| `inbox-fases` | regel | `3600e3` | `server.mjs:2219` |
| `inkoop-exact` | regel | `60e3` | `server.mjs:1972` |
| `inkoop-label` | regel | `60 * 60e3` | `server.mjs:1965` |
| `kantoor` | ai | `1000` | `kantoor/motor.mjs:1207` |
| `kantoor-opener` | regel | `2 * 60e3` | `server.mjs:1830` |
| `keten-beantwoord` | regel | `5 * 60e3` | `server.mjs:1820` |
| `keten-vanzelf` | regel | `5 * 60e3` | `server.mjs:1833` |
| `klem` | [onbekend] | `60e3` | `achtergrond.mjs:422` |
| `kort` | [onbekend] | `60e3` | `achtergrond.mjs:434` |
| `lang` | [onbekend] | `60 * 60e3` | `achtergrond.mjs:328` |
| `learning-push` | regel | `5 * 60e3` | `server.mjs:2107` |
| `learning-week` | ai | `30 * 60e3` | `server.mjs:2234` |
| `licentie` | regel | `3600e3` | `server.mjs:2374` |
| `locatie-opruimen` | regel | `3600e3` | `server.mjs:2223` |
| `mail-concept-opdracht` | ai | `2 * 60e3` | `server.mjs:1859` |
| `mail-filter` | regel | `60e3` | `server.mjs:1885` |
| `mail-koppelregel` | regel | `10 * 60e3` | `server.mjs:1873` |
| `mail-planblok` | regel | `15 * 60e3` | `server.mjs:1919` |
| `mail-projectbijlage` | regel | `10 * 60e3` | `server.mjs:1889` |
| `mail-projectlog` | regel | `10 * 60e3` | `server.mjs:1879` |
| `mail-ronde` | ai | `5 * 60e3` | `server.mjs:1867` |
| `mail-samenvatting` | ai | `2 * 60e3` | `server.mjs:1887` |
| `mail-stil` | regel | `30 * 60e3` | `server.mjs:2043` |
| `mail-sync` | regel | `15_000` | `server.mjs:1843` |
| `mail-weging` | ai | `60e3` | `achtergrond.mjs:348` |
| `mail-weging` | ai | `60_000` | `server.mjs:1896` |
| `meeting-voorbereiding` | ai | `15 * 60e3` | `server.mjs:2317` |
| `notitie-dossier` | ai | `30_000` | `server.mjs:2325` |
| `offboarding` | regel | `3600e3` | `server.mjs:2273` |
| `offerte-uit-mail` | ai | `2 * 60e3` | `server.mjs:1949` |
| `offertemail` | regel | `300_000` | `server.mjs:2353` |
| `ontvangst-push` | regel | `60e3` | `server.mjs:2103` |
| `opruimen` | regel | `3600e3` | `server.mjs:2208` |
| `oude-dagen` | [onbekend] | `60e3` | `achtergrond.mjs:471` |
| `payroll` | regel | `60 * 60e3` | `server.mjs:2033` |
| `po` | regel | `10 * 60e3` | `server.mjs:1956` |
| `privacyfilter` | regel | `10 * 60e3` | `server.mjs:1746` |
| `project-auto` | regel | `3600e3` | `server.mjs:2365` |
| `projectnotitie` | ai | `2 * 60e3` | `server.mjs:2300` |
| `projecttaken-notion` | regel | `60_000` | `server.mjs:2075` |
| `regels` | regel | `15 * 60e3` | `server.mjs:2288` |
| `reiskosten` | regel | `30 * 60e3` | `server.mjs:1926` |
| `seizoen-moeilijkheid` | ai | `30 * 60e3` | `server.mjs:1940` |
| `seizoen-push` | regel | `15 * 60e3` | `server.mjs:2122` |
| `stemnotitie` | ai | `60e3` | `server.mjs:2314` |
| `stemnotitie-opruimen` | regel | `24 * 3600e3` | `server.mjs:2315` |
| `stil` | [onbekend] | `60e3` | `achtergrond.mjs:318` |
| `stil` | [onbekend] | `60e3` | `achtergrond.mjs:335` |
| `support-escalatie` | regel | `5 * 60e3` | `server.mjs:2147` |
| `teambord` | regel | `60e3` | `server.mjs:2131` |
| `triage` | regel | `15 * 60_000` | `server.mjs:2084` |
| `uren-automaat` | regel | `3600_000` | `server.mjs:2393` |
| `uren-herinnering` | regel | `5 * 60e3` | `server.mjs:2114` |
| `verslag` | regel | `60e3` | `server.mjs:2337` |
| `voortgang` | regel | `60 * 60e3` | `server.mjs:2002` |
| `webaanvraag` | regel | `5 * 60e3` | `server.mjs:2213` |
| `werk-intake` | regel | `60e3` | `server.mjs:2203` |
| `werk-overdracht` | regel | `5 * 60e3` | `server.mjs:2155` |
| `werk-push` | regel | `60e3` | `server.mjs:2136` |
| `werk-spiegel` | regel | `15 * 60_000` | `server.mjs:2059` |
| `werk-stagepool` | regel | `3600e3` | `server.mjs:2167` |
| `werk-terugkerend` | regel | `3600e3` | `server.mjs:2160` |
| `werknemers` | regel | `60e3` | `server.mjs:2224` |
| `wispr` | regel | `15 * 60e3` | `server.mjs:2275` |

## In `SOORT`, maar geen aanroep van `elke` gevonden

Deze namen staan in de lijst zonder eigen timer met dit patroon (bijvoorbeeld gestart vanuit een andere ronde).

- `feedback-indeling` (ai)
- `feedback-ronde` (ai)
