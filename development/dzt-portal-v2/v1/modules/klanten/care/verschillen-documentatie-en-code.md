# Care: verschillen tussen documentatie en code

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:284` en `CLAUDE.md:719-720`: de grens van de overstap is 1 januari 2027; commentaar `care.mjs:33-34` en `care.mjs:40`: wat in 2026 hier staat is een proefdubbel, een Harvest-uur van na 1-1-2027 is een dubbel | `UREN_VANAF` is `2026-11-28` (`facturen.mjs:84-87`), met het commentaar dat de overstap sinds 27 november 2026 op 28 november ligt. `care.mjs` en `care/rapport.mjs` rekenen met die waarde (`care.mjs:42`, `care.mjs:61-62`, `care/rapport.mjs:182`) |
| `migraties/1221-care-rapport.sql:4-5` en de toelichting van `care.rapport` (`:42`): na goedkeuren een mailvoorstel in Command, Zet in Gmail is de klik van de eigenaar | Goedkeuren maakt geen mailvoorstel en geen Gmail-concept (`care/rapport.mjs:13-16`, `care/rapport.mjs:594-623`); de kolom `care_rapport.draft_id` wordt door de gelezen code niet geschreven, alleen gelezen (`care/rapport.mjs:455`, `care/rapport.mjs:501`) |
| `CLAUDE.md:3192`: een melding naar het doorloopmenu is een rij in `inbox` met pad `#caremaken/<id>` | Het pad `caremaken` komt in de code alleen voor in de router van het portaal (`portaal/portaal.js:2802`); een plek die zo'n rij maakt is niet gevonden `[alleen documentatie]` |
| `CLAUDE.md:3191`: het doorloopmenu alleen voor de eigenaar | Het scherm opent met `ik.command` (`portaal/portaal.js:2802`); de route vraagt `factuur.schrijven` (`care.mjs:142`), dat alleen het account van de eigenaar houdt (`server.mjs:322`, `server.mjs:524`). Het resultaat is gelijk; de keuring zit op een andere plek |
| `CLAUDE.md:3151`: het rapport staat in My DZT onder Maintenance › Care reports | De mails en het commentaar zeggen "onder Reports" (`care/rapport.mjs:13`, `care/rapport.mjs:118`, `care/rapport.mjs:132`, `care/rapport.mjs:146`). Welke kop het klantportaal toont, is niet gelezen `[onbekend]` |
| `CLAUDE.md:3171`: op het portaal staan `/carerapport` en `/api/carerapporten` in de lijst voor iedereen | Ook `/api/carecontract` staat in die lijst (`server.mjs:267`); de routes zelf laten alleen de eigenaar toe (`care/rapport.mjs:532`, `care/rapport.mjs:542`) |
| Commentaar `care/rapport.mjs:6` en `server.mjs:2184-2185`: de ronde maakt een concept over het vorige kwartaal | De ronde doet ook maanden (`care/rapport.mjs:413-418`); `care/rapport.mjs:17` en `CLAUDE.md:3156` noemen dat wel |
| `CLAUDE.md:3192`: `POST /api/care` neemt `techneut_id` en `rapport_vorm` aan | Klopt (`care.mjs:86`); het venster in Facturen stuurt ze niet mee (`sales/schermen.js:1871`, `sales/schermen.js:1877-1878`) |
| Commentaar `migraties/1134-care-reis.sql:2`: een regel loopt de kalender elke dag na | De taak draait elk uur vanaf 07:00 (`server.mjs:2176-2177`); elk moment komt één keer door de vaste sleutel (`care/ronde.mjs:41-43`) |

Niet als verschil gevonden in de gelezen secties: de termijn vooraf, het meerwerk achteraf, wijzigen tot de eerste factuur, de rechten op het rapport, de poort, de flags en hun beginwaarden en de grenzen van `care_mail` komen overeen met `CLAUDE.md:714-727` en `CLAUDE.md:3133-3195`.
