# Assistent en gesprek: toetsen

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `assistent/toets.mjs` | ja (`toets:bouw` of `toets:keten` in `package.json`; los: `npm run toets:assistent`, `package.json:167`) | De assistent-API over een echte socket met een eigen testsleutel: health, auth, sessie, misvormde invoer (nooit 500), fixtures, replay, voorstellen, WRITE uit, rate limit, sessie wissen, foutvorm en instellingen (`assistent/toets.mjs:1-2`, `assistent/toets.mjs:41-165`) |
| `assistent/toets-briefing.mjs` | ja | De briefing en de agenda: `now_event` en `next_event`, de agendalijst, mail, taken, signalen, `stelSamen` met privé en uitval, `maakBriefing` met geheugen, de route met auth, Origin en limiet (`assistent/toets-briefing.mjs:1-3`, `assistent/toets-briefing.mjs:13-136`) |
| `scherm/toets.mjs` | ja (los: `npm run toets:scherm`, `package.json:146`) | De bloklijst, `POST /api/scherm` en de stroom, de todo-schrijver, `GET /api/project` met de inkoop, privé bij de gespreksnotities, de gesprekstools tegen een nep-API (`concept_maken` met rapport en `opdracht_id`, tips, orders, `offerte_akkoord`), de guard op verzend- en verwijderpaden, het agent-slot en `mcp-http.mjs` (`scherm/toets.mjs:1-4`, `scherm/toets.mjs:27-353`) |
| `vraagdzt/toets.mjs` | ja (los: `npm run toets:vraagdzt`, `package.json:188`) | De keuring van een beslisboom ook voor de zaaibomen, sleutels en keuze van regels; tegen de database de standen, de rechten, de schaduw, de techlead, sleutels zonder IP of login, de stagiair, laag 3 met het privacyfilter, de duim, Wat we al weten, regels en meting, een kapotte of gewijzigde boom en de audit (`vraagdzt/toets.mjs:1-5`, `vraagdzt/toets.mjs:12-156`) |
| `kantoor/toets-vraag.mjs` | ja (`package.json:18`; los `npm run toets:vraag`, `package.json:93`) | De oudere Vraag DZT (`kantoor/vraag.mjs`, ASS-50): het tekstbestand alleen met `goedgekeurd: ja` en de echte versie gaat mee (`kantoor/toets-vraag.mjs:11-13`), geen geldwoord in de context (`kantoor/toets-vraag.mjs:15-17`), de stand `uit` na 1344, 404 bij `uit` en voor de agent, 400 bij een te korte vraag (`kantoor/toets-vraag.mjs:65-70`); verder niet regel voor regel gelezen. Het toetsbestand hoort bij de module kantoor-motor |
| `voorstel-toets.mjs` | ja (deel) | De koppeling als agent leest en past een voorstel aan en zet het nooit in Gmail (`voorstel-toets.mjs:138-159`); het bestand hoort sinds 21 december 2026 bij de module mail-weging-en-concepten |

Van de toetsbestanden zijn de koppen van de blokken gelezen en enkele blokken helemaal (`scherm/toets.mjs:301-353`, `vraagdzt/toets.mjs:95-160`), niet elke bewering.

## Wat de toetsen niet dekken, voor zover te zien

- De tools van `mcp.mjs` zelf (uren, offertes, import, rapport, notities): geen toets gevonden die ze aanroept.
- De klanttools, `ketenstappen_lezen` en de mailtools: geen aanroep in de guard (`scherm/toets.mjs:303-306`). Dat ze op afstand 404 krijgen, wordt niet getoetst; de toets eist wel dat ze op afstand geregistreerd zijn (`scherm/toets.mjs:349`).
- De tools van ASS-39 in de bestanden van deze module.
- De app-kant van het scherm-kanaal (`schermToon`, de pil, `BLOK_TEKEN`) en de schermen van Vraag DZT in `dzt-schil.js` en `werk/scherm.js`.
- `GET /api/vraagdztboom` als losse route.
- Het commando `node vraagdzt/vraag.mjs`.
- Het beheerscript `scripts/vraag.mjs` (ASS-49): geen toets gevonden die het aanroept. `kantoor/toets-vraag.mjs` zet `vraag_team` met een eigen query (`kantoor/toets-vraag.mjs:61`); `vraagdzt/toets.mjs:46` toetst alleen dat migratie 1344 de stand op `uit` zet.
