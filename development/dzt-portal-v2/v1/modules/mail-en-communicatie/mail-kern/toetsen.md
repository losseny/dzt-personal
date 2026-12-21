# Mail-kern: toetsen

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `mail/toets.mjs` (3921 regels) | ja, `toets:keten` (`package.json:18`); los `npm run toets:mail` (`package.json:44`) | De gedeelde toets van de drie mailmodules, tegen een eigen database in het toets-cluster met een nagebootste Gmail, nooit tegen Google (`mail/toets.mjs:1-3`). Blokken van Mail-kern: identiteit en rechten (`:142`), verbinden (`:155`), eerste import (`:179`), plannen en antwoorden (`:231`), folders (`:300`), uren, project en Linear (`:466`), bakken en Klaar (`:565`), vaste regels (`:602`), Gevraagd aan jou en Je wacht op (`:708`), push (`:1032`), archiveren in Gmail (`:1807`), Beantwoord (`:2821`), de datacheck van 21 oktober (`:2846`), reismail in de HTML (`:2974`), de regeltabel (`:3440`), het afzendergeheugen (`:3521`), de supportmailbox (`:3588`), het eenmalige tekstherstel van MLK-55 (`:3042-3082`). Ook de werklijst (`:1635`, `:1718`, `:2088`) en de onderdelen van de andere mailmodules. Aan het eind worden de logs gekeurd op geheimen en mailinhoud (`:81`) |
| `mail/weergave-toets.mjs` (157 regels) | ja, vanuit `mail/toets.mjs:8` | `mailSegmenten` op verzonnen tekst met alleen `example.com` (`mail/weergave-toets.mjs:1-2`) |
| `mail/gmail/toets-prullenbak.mjs` (14 regels) | ja, `toets:keten` (`package.json:18`) | Een concept in de prullenbak telt als weg (`mail/gmail/toets-prullenbak.mjs:1-14`) |
| `werklijst-toets.mjs` | ja, vanuit `toets.mjs:3029` | De pure regels van `globalThis.werklijst` uit `mailweergave.js` (`mailweergave.js:179`); niet in de bronnen van deze module, niet gelezen |

Van `mail/toets.mjs` zijn alleen de koppen van de blokken gelezen en de regels die een zoekopdracht op een pad opleverde.

## Wat de toetsen niet dekken, voor zover te zien

- Op `POST /api/v1/threads/:id/classification` en `POST /api/v1/mailboxes/:id/sync` gaf een zoekopdracht in `mail/toets.mjs` geen treffer.
- Het losse venster (`mailclient/`), de teller in het menu, het scherm Mail-instellingen en de offline-wachtrij van mail in Command: geen toets gevonden.
- `mail/cc-datum.js`: geen toets in de repo (geen toetsbestand noemt `cc-datum`, gezocht op 21 december 2026). Voor `mail/cc-dagzin.js`, sinds 21 december 2026 bij mail-weging-en-concepten, noemt het commentaar een toets in het Command Center (`mail/cc-dagzin.js:7-8`).
- De tweede Gmail-koppeling (`gmail.mjs`) wordt in dit bestand alleen getoetst voor Zet in Gmail en de handtekening (`mail/toets.mjs:1377`, `mail/toets.mjs:3418`); andere toetsen in de modules die hem gebruiken, zijn niet nagegaan.
