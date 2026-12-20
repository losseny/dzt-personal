# Identiteit: verschillen tussen documentatie en code

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie of een commentaar zegt | Wat de code doet |
|---|---|
| `docs/FRONTEND_BACKEND_CONTRACT.md:176`: een scherm dat `slot: 'dicht'` ziet, stuurt naar `/slot` | In de gelezen schermen (`app.js`, `dzt-schil.js`, `portaal/`, `urenapp/urenapp.js`, `werk/scherm.js`) is geen code gevonden die op `slot` reageert. `docs/overdracht/2026-12-18-eigenaarslot.md:12-13` noemt dit als niet gebouwd. De server geeft bij een navigatie zelf de ontgrendelpagina (`server.mjs:1536`) |
| `docs/FRONTEND_BACKEND_CONTRACT.md:169`: `codeapp/start` geeft `geheim` en `qr` | Het antwoord bevat ook `uri` (`eigenaarslot/slot.mjs:133`) |
| `CLAUDE.md`: geen sectie over het tweede slot gevonden bij zoeken op `eigenaarslot`, `eigenaar_slot` en `passkey` | Het slot staat in `eigenaarslot/`, `server.mjs:1511-1540` en migratie 1530; de beschrijving staat in `docs/FRONTEND_BACKEND_CONTRACT.md:163-176` en `docs/handboek/moduleoverzicht.md:95` |
| `CLAUDE.md:533`: toegang per persoon kan voor Mail, Uren, Ritten en bonnen, Offertes en producten, Facturen en Tarieven | `MODULES` heeft elf modules: ook Geld en bank, Notities, Command Center, Werk en Sales (`hulp.mjs:44-57`) |
| `CLAUDE.md:41`: inloggen gaat via Cloudflare Access | Daarnaast: de Google-login op `app.` en `uren.` (`server.mjs:1486`), lokaal zonder inloggen (`server.mjs:426`), het agent-account (`server.mjs:422`) en op `mijn.` een eigen login (`server.mjs:435`). `CLAUDE.md:449` beschrijft de Google-login wel |
| `CLAUDE.md:1714` en het commentaar in `server.mjs:373`: het agent-account wordt herkend met het geheim `uren-mcp-agent` | De server leest het geheim onder de naam `mcp-agent` (`server.mjs:1752`). Of dat dezelfde plek onder een andere naam is, is `[onbekend]` |
| `docs/onderzoek-eigen-login.md:37-38`: het cookie van de inlogstap heeft `Path=/auth` | Het pad is `/auth/google` (`google-login.mjs:18`, `google-login.mjs:53`) |
| `docs/onderzoek-eigen-login.md:107`: audit bij inloggen, mislukte koppeling, uitloggen en ingetrokken sessies | Audit is er bij de eerste koppeling en bij inloggen (`google-login.mjs:79`, `google-login.mjs:86`); uitloggen en een geweigerde login schrijven geen audit (`google-login.mjs:60-71`, `google-login.mjs:81`, `google-login.mjs:106-110`). Sessies intrekken staat in de audit als `gebruiker.gewijzigd` of `gebruiker.access_ontkoppeld` (`server.mjs:784`, `server.mjs:805`) |
| `docs/onderzoek-eigen-login.md:104-105`: er komt een toets die elke route zonder cookie aanroept en 401 verwacht | Niet gevonden in de gelezen koppen van `toets.mjs`; `toets.mjs:229` toetst `GET /api/ik` zonder identiteit `[onbekend]` |
| `docs/onderzoek-eigen-login.md:119-121` (stap 3): Access uitzetten, daarna gaat de Access-tak uit `maakWie` | De Access-tak staat er op het meetpunt en is voor zes adressen de enige login (`server.mjs:428-434`) |
| `docs/onderzoek-eigen-login.md:14-15` (14 oktober 2026): geen passkeys | Het tweede slot gebruikt passkeys voor het account van de eigenaar (`eigenaarslot/slot.mjs:150-178`), op een later besluit (18 december 2026, zie [herkomst](herkomst.md)) |
| Kop van `server.mjs:2-3`: van buiten alleen via de tunnel op `uren.` met Access | De server kent negen publieke hostnamen (`server.mjs:226-273`, `server.mjs:356`) en een tweede luisteraar voor de eigen voordeur van `mijn.` (`server.mjs:1793-1800`) |
| Kop van `server.mjs:5`: identiteit is Access of lokaal | Ook de eigen sessie en het agent-account (`server.mjs:422`, `server.mjs:1486`) |
| `migraties/1196-kantoorscherm.sql:3`: de router laat de rol kantoorscherm alleen `GET /api/kantoorscherm` door | `KANTOORSCHERM_ROUTES` bevat alleen `GET /api/dashboard` (`server.mjs:364`) |
| `eigenaarslot/slot.mjs:10`: zonder ontgrendeling vallen geld, Sales, HR, mail, beheer en `cc.eigenaar` weg | `SLOT_RECHT` haalt elk recht weg dat begint met `cc.`, en ook `amex.`, `product.`, `koppeling.` en `audit.` (`eigenaarslot/slot.mjs:32`); het commentaar op `eigenaarslot/slot.mjs:30-31` noemt de audit wel |
| `google-login.mjs:6`: eerste keer koppelen op e-mail, daarna wint de `sub` | Komt overeen (`google-login.mjs:76-78`). Geen verschil |
| `migraties/951-scherm.sql:16-17` en `server.mjs:370`: Beheer, Actief is de schakelaar van het agent-account | Het scherm heet in de code Accounts onder Instellingen (`app.js:574`, `app.js:3127`); het vinkje Actief staat in het venster van een account (`app.js:2934`) |

Niet als verschil gevonden in de gelezen secties: de keuring van de JWT tegen de kop van `access.mjs:1-9`; de regels van het tweede slot tegen de kop van `eigenaarslot/slot.mjs:1-19` op de punten ontgrendelen, inschrijven, herstel en de duur; `CLAUDE.md:2280-2302` over de pagina Geen toegang; `CLAUDE.md:4003` over de hoge rollen.
