# WNL-01 Een werkplek inrichten: sleutel en schakelaars

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server maakt de beheerder een sleutel voor een werkplek (een computer waarop Claude Code draait), trekt een sleutel in, zet het ontvangen van seinen of het belletje aan of uit en ziet de stand van de module.
- **Stand in v1:** aan, alleen als opdracht op de server: `npm run werknemers` (`package.json:142`). Het portaal zelf kan geen sleutel maken of intrekken (`scripts/werknemers.mjs:1`).
- **Wie:** wie het script op de server draait. Het opent de database met de rol eigenaar (`scripts/werknemers.mjs:19`). De runtime-rol `dzt_uren` mag `werknemer_werkplek` alleen lezen (`migraties/1293-werknemers.sql:54-56`).
- **Schermen:** geen scherm; uitvoer in de opdrachtregel.
- **Routes, functie of taak:** geen route; het script `scripts/werknemers.mjs:1-38`.
- **Regels:**
  - Toegestane vormen: `stand`, `aan|uit sein|belletje`, `sleutel nieuw <label>` en `sleutel intrekken <id>`; elke andere vorm toont de gebruiksregel en stopt met code 1 (`scripts/werknemers.mjs:13-17`).
  - `sleutel nieuw`: 32 willekeurige bytes als base64url (`scripts/werknemers.mjs:24`). In de database komt alleen de SHA-256 (`scripts/werknemers.mjs:25`, `werknemers/kern.mjs:120`). De sleutel verschijnt één keer op het scherm, met de plek waar hij moet staan: `~/.claude/werkplek-sleutel` (`scripts/werknemers.mjs:26-27`).
  - Het label is 1 tot 40 tekens (`scripts/werknemers.mjs:15`, `migraties/1293-werknemers.sql:8`).
  - `sleutel intrekken` zet `actief` op false; een onbekend id geeft een melding en code 1 (`scripts/werknemers.mjs:29-30`). De sessies van die werkplek blijven staan.
  - `aan|uit sein` zet de vlag `werknemers`; `aan|uit belletje` zet `werknemers.belletje` (`scripts/werknemers.mjs:22`).
  - Na elke opdracht toont het script de stand: beide vlaggen, de werkplekken met id, label en of ze zijn ingetrokken; daarnaast het aantal sessies per stand van de laatste 24 uur (`scripts/werknemers.mjs:32-37`). Een sleutel staat nooit in die stand (toets `werknemers/toets.mjs:112`).
- **Gegevens:** schrijft `werknemer_werkplek`, `feature_flag`; leest `ai_sessie`.
- **Toets:** `werknemers/toets.mjs:103` (runtime maakt geen sleutel), `werknemers/toets.mjs:111-112` (stand).
- **Zekerheid:** `[gecontroleerd]`. Het script staat in `scripts/`, dat volgens de indeling bij de module uitrol-en-bewaking hoort.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De keuring van de opdracht | `scripts/werknemers.mjs:13` |
| Sleutel maken, intrekken, vlaggen zetten | `scripts/werknemers.mjs:21-31` |
| `sleutelHash` | `werknemers/kern.mjs:120` |
