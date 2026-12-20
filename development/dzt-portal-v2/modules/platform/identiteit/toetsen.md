# Identiteit: toetsen

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `eigenaarslot/toets.mjs` | ja (`package.json:18`); los met `npm run toets:eigenaarslot` (`package.json:49`) | De regel `SLOT_RECHT` (`:13-19`); alleen het account van de eigenaar via Access kent de routes (`:56`); de schaduw weigert niets (`:61`); de code-app instellen met tien herstelcodes (`:64`); een tweede factor alleen ontgrendeld (`:81`); een passkey P-256 (`:88`); aan alleen met het commando (`:115`); dicht zonder ontgrendeling (`:120`); een ander account en lokaal merken niets (`:134`); ontgrendelen met de code-app per adres (`:138`); na 12 uur dicht (`:150`); de passkey (`:154`); een herstelcode een keer (`:163`); vijf keer fout (`:169`); de laatste passkey (`:178`); de audit zonder code (`:185`); herstel (`:190`); de koppeling op afstand zonder Sales (`:199`); een tunnel is niet lokaal (`:202`) |
| `toets.mjs` | ja (`package.json:18`) | De runtime-rol kan rechten niet wijzigen (`toets.mjs:72`); identiteit op issuer en subject (`toets.mjs:226-235`); sessies opruimen (`toets.mjs:308-329`); rechten per route en rol (`toets.mjs:354`); accounts: hoge rollen, wijzigen, resetten, verwijderen, het eigenaarsaccount (`toets.mjs:373-434`); normuren (`toets.mjs:573-574`); een module uit (`toets.mjs:1597-1603`, `toets.mjs:2185-2197`); `maakWie` (`toets.mjs:2742-2750`); de Access-JWT (`toets.mjs:2752-2770`); inloggen met Google met sessie, uitloggen en de limiet (`toets.mjs:2771-2890`) |
| `urenapp/toets.mjs` | ja (`package.json:18`) | De pagina Geen toegang en `opslot.js` (`urenapp/toets.mjs:52-70`) |
| `portaal/toets.mjs` | ja (`package.json:18`) | Paden die op het portaal niet mogen bestaan (`portaal/toets.mjs:41`) |
| `salesapp/toets.mjs`, `learning/toets.mjs`, `werk/toets-partner.mjs`, `werk/toets-service.mjs`, `kantoorscherm/toets.mjs`, `klantportaal/toets.mjs`, `urenmcp/toets.mjs`, `scherm/toets.mjs` | niet nagekeken per bestand | Gebruiken de functies van de sloten per adres of rol of het agent-account; niet gelezen |

Van `eigenaarslot/toets.mjs` en `toets.mjs` zijn de koppen van de blokken gelezen en een deel van de beweringen, niet elke regel. Wat een blok precies beweert is voor de niet gelezen regels `[onbekend]`.

Wat de toetsen niet dekken, voor zover te zien in de gelezen koppen:

- De inlogpagina en de ontgrendelpagina in een browser (`login.html`, `eigenaarslot/slot.html`, `eigenaarslot/slot.js`); `docs/overdracht/2026-12-18-eigenaarslot.md:16` zegt dat er geen screenshots zijn gemaakt.
- Het scherm Accounts in `app.js`.
- `POST /api/eigenaarslot/vergrendel` en `POST /api/eigenaarslot/herstelcodes`: geen eigen kop gevonden.
- Het ophalen van sleutels bij een storing (`access.mjs:75-81`): niet teruggezocht.
- De stap met `ik.access` naast de sessie (`server.mjs:1595`): niet teruggezocht.
- `stagiairMag` op `app.`: geen toets opgezocht.
