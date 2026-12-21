# PRV-28 Het leiderschapsrapport maken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke week en elke maand schrijft een model een rapport over het leiderschap en de keuzes van de eigenaar, uit de eigen
  reflecties, het kompas, doelen en gewoontes, de handelingen in het portaal en het patroon van de zakelijke agenda. Daarna een push
  zonder inhoud.
- **Stand in v1:** achter de flag `groei.rapport` (false, `migraties/1010-groei-rapport.sql:23`). De taak kijkt alleen naar die vlag, niet
  naar `cc.groei` (`groei/rapport.mjs:222`). Gebruikt een model: `opus` via de CLI, klok van zes minuten (`groei/rapport.mjs:193-196`).
- **Wie:** de taak, voor de eigenaar; ook `npm run groei -- rapport week|maand` (`scripts/groei.mjs:4`).
- **Schermen:** geen; lezen is PRV-29. De push opent Command `#groei/rapport` (`groei/rapport.mjs:242`).
- **Routes, functie of taak:** achtergrondtaak `groei-rapport`, elke `15 * 60e3` ms (`server.mjs:2247-2252`), soort `ai`
  (`achtergrond.mjs:39`), één uitkomst per periode (`achtergrond.mjs:60`); `rapportRonde` (`groei/rapport.mjs:221-235`), `periodes`
  (`groei/rapport.mjs:33-44`), `verzamel` (`groei/rapport.mjs:107-127`), `rapportPrompt` (`groei/rapport.mjs:131`), `keurRapport`
  (`groei/rapport.mjs:183-191`), `maakRapport` (`groei/rapport.mjs:199-211`), `stuurNaarEigen` (`groei/rapport.mjs:237-247`).
- **Regels:**
  - De week (maandag tot en met zondag) is klaar vanaf zondag 19:00; de maand vanaf de 1e om 08:00 (`groei/rapport.mjs:20`,
    `groei/rapport.mjs:29-44`). Een gemiste beurt wordt later ingehaald (`groei/rapport.mjs:30-31`).
  - Geen rapport over een periode die vóór 19 oktober 2026 eindigde (`groei/rapport.mjs:21-22`, `groei/rapport.mjs:225`).
  - Eén claim per periode, ook als het mislukt: geen herhaling op het model; opnieuw alleen met het script (`groei/rapport.mjs:213-214`,
    `groei/rapport.mjs:217-220`).
  - Twee pogingen; bij een stopcode (login, limiet, CLI ontbreekt, toets, AI uit) meteen stoppen (`groei/rapport.mjs:202-206`).
  - Keuring: 1200 tot 14000 tekens, vaste kopjes, geen link, geen klantnaam (`groei/rapport.mjs:24`, `groei/rapport.mjs:183-191`).
  - Wat erin gaat: gelezen leerstukken met reflecties en antwoorden, eigen vragen, kompas, doelen en gewoontes met afvinkdagen, bij de
    maand de weekrapporten (`groei/rapport.mjs:80-93`, `groei/rapport.mjs:109-117`); van de audit alleen actiecodes met aantallen, hooguit
    40 (`groei/rapport.mjs:118-121`); de board-tips van de periode (`groei/rapport.mjs:122`); eigen woorden uit een bestand buiten de repo
    zonder klantnamen (`groei/rapport.mjs:23`, `groei/rapport.mjs:50`, `groei/rapport.mjs:123`); van de agenda alleen soort en duur van
    zakelijke blokken (`groei/rapport.mjs:7-8`, `groei/rapport.mjs:67-78`).
  - Het pad naar dat bestand staat hard in de code met een gebruikersnaam (`groei/rapport.mjs:23`, namen niet overgenomen).
  - De push gaat alleen naar toestellen van de eigenaar die niet voor Uren zijn, niet in de stille uren (`groei/rapport.mjs:231`,
    `groei/rapport.mjs:238-239`).
  - Het rapport staat alleen in `personal_groei`; in het log alleen soort, periode en codes (`groei/rapport.mjs:8`, `server.mjs:2248`).
- **Gegevens:** leest `personal_groei.leer_stuk`, `leer_vraag`, `roadmap`, `stap`, `fase`, `afvink`, `rapport`; `audit_event`,
  `gebruiker`, `board_tip`, `klant`, `push_toestel`, `app_users`; schrijft `personal_groei.rapport`, `push_toestel`.
- **Toets:** `groei/rapport-toets.mjs:5-21` (periodes, eigen woorden, keuring); `achtergrond.mjs:408-415` (de stand van de taak).
- **Zekerheid:** `[gecontroleerd]`; de prompt (`groei/rapport.mjs:131-181`) is niet nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('groei-rapport', ...)` | `server.mjs:2249` |
| `rapportRonde`, `claim`, `maakRapport`, `verzamel` | `groei/rapport.mjs:221`, `213`, `199`, `107` |
| `periodes`, `eigenWoorden`, `agendaPatroon`, `keurRapport` | `groei/rapport.mjs:33`, `50`, `67`, `183` |
| `PRIVE_SQL` | `groei/rapport.mjs:80` |
