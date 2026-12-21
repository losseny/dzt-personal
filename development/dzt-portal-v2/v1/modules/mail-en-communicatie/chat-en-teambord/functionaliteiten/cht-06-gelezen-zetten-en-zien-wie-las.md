# CHT-06 Gelezen zetten en zien wie las

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat je in een gesprek hebt gezien, staat op gelezen, ook in de inbox; onder je eigen laatste bericht zie je Verstuurd, Gelezen of wie het las.
- **Stand in v1:** aan.
- **Wie:** lid van het gesprek.
- **Schermen:** het gesprek (`werk/scherm.js:4583-4593`, `werk/scherm.js:4636`, `werk/scherm.js:4641`, `werk/scherm.js:4683`).
- **Routes, functie of taak:** `POST /api/chat/:id` met `{ gelezen: <bericht-id> }` (`chat/routes.mjs:259-267`); het deel `gelezen` van `GET /api/chat/:id` (`chat/routes.mjs:206-208`).
- **Regels:**
  - `gelezen` moet een getal van 1 tot 15 cijfers zijn (`chat/routes.mjs:260-261`). De route kijkt niet of dat bericht in dit gesprek staat; `gelezen_tot` wordt het grootste van oud en nieuw (`chat/routes.mjs:262`).
  - In de inbox van de lezer gaan op gelezen: de regel `chat:<gesprek>`, de regels `chatkoppel:<gesprek>:…` en de regels `chatnoem:<gesprek>:<bericht>` tot en met dit bericht (`chat/routes.mjs:264-265`).
  - `gelezen` in het antwoord: per ander actief lid de naam en `gelezen_tot` (`chat/routes.mjs:207-208`).
  - Het scherm zet gelezen bij het openen en bij elk nieuw bericht (`werk/scherm.js:4593`, `werk/scherm.js:4636`, `werk/scherm.js:4683`), ook als de lezer niet onderaan staat.
  - De regel onder je bericht verschijnt alleen als jouw bericht het laatste van het gesprek is: Verstuurd als niemand het las, Gelezen bij een gesprek met één collega, in een groep "Gelezen door iedereen" of "Gelezen door" met voornamen (`werk/scherm.js:4587-4591`).
- **Gegevens:** schrijft `chat_lid.gelezen_tot`, `inbox.gelezen`; leest `chat_lid`, `gebruiker`.
- **Toets:** `chat/toets.mjs:54`, `chat/toets.mjs:62` (gelezen per lid), `chat/toets.mjs:79` (genoemd op gelezen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/chat/:id'` (gelezen) | `chat/routes.mjs:259` |
| `zetGelezen` | `werk/scherm.js:4587` |
