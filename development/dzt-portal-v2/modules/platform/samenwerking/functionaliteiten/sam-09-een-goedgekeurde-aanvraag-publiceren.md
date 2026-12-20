# SAM-09 Een goedgekeurde aanvraag publiceren (Codex)

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het script voegt de goedgekeurde commit samen in de productiemap, zonder herstart, na de volle toetsketen. Antwoordt het portaal daarna niet goed, dan draait het de samenvoeging meteen terug.
- **Stand in v1:** achter de vlag `codex.publicatie` (beginwaarde `false`, `migraties/1506-codex-publicatie.sql:19-21`): met de vlag uit weigert de opdracht (`scripts/codex.mjs:63`). `AGENTS.md:120-122` zegt dat de schakelaar op 16 december 2026 uit staat `[alleen documentatie]`; de stand in productie op het meetpunt is `[onbekend]`.
- **Wie:** wie het script draait op de server; geen controle op `DZT_AGENT` bij deze opdracht (`scripts/codex.mjs:61-85`).
- **Schermen:** geen scherm; `npm run codex -- publiceer <id> <worktree>` (`scripts/codex.mjs:6`).
- **Routes, functie of taak:** `scripts/codex.mjs:61-85` (module uitrol-en-bewaking); het venster komt uit `inVenster` (`codex/publicatie.mjs:18-23`).
- **Regels:** in deze volgorde: de vlag staat aan (`scripts/codex.mjs:63`); de stand is `goedgekeurd` (`scripts/codex.mjs:64`); het is binnen een uitrolvenster (`scripts/codex.mjs:65`); de worktree en de branch staan op de goedgekeurde commit (`scripts/codex.mjs:66`); de worktree is schoon (`scripts/codex.mjs:67`); `module-1-uren` staat nog op de basis van de aanvraag (`scripts/codex.mjs:68`); de bestanden vallen nog in `FRONTEND` (`scripts/codex.mjs:69`); de productiemap staat op `module-1-uren` zonder ongecommitte wijzigingen (`scripts/codex.mjs:70`, `scripts/codex.mjs:23-26`). Dan draait `npm run toets` in de worktree; is die rood, dan wordt de stand `mislukt` met de reden `keten rood` (`scripts/codex.mjs:72-73`). Na de keten controleert hij de basis, het venster en de productiemap opnieuw (`scripts/codex.mjs:74-75`). De samenvoeging is een merge zonder fast-forward met een vast bericht (`scripts/codex.mjs:76`). Daarna vraagt hij `/api/health` en `/portaal.js` op de lokale poort; faalt één van beide, dan volgt een revert en de stand `mislukt` (`scripts/codex.mjs:27-33`, `scripts/codex.mjs:78-82`). Anders wordt de stand `gepubliceerd` met `merge_sha` en `gepubliceerd_op` (`scripts/codex.mjs:83`). De vensters zijn 08:00-08:30, 12:30-13:00 en 18:00-18:30 in de tijdzone `Europe/Amsterdam` (`codex/publicatie.mjs:18-22`).
- **Gegevens:** leest `feature_flag`; schrijft `codex_publicatie`.
- **Toets:** `codex/toets.mjs:9-12` (de vensters, ook in zomertijd); voor het script zelf geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de code. Of er ooit een publicatie langs deze route is gedaan, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `publiceer` | `scripts/codex.mjs:61` |
| `schoonProd`, `gezond` | `scripts/codex.mjs:23`, `scripts/codex.mjs:27` |
| `VENSTERS`, `inVenster` | `codex/publicatie.mjs:18`, `codex/publicatie.mjs:19` |
