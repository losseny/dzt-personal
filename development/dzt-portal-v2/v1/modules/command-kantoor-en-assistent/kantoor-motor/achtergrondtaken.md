# Kantoor-motor: achtergrondtaken

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit `SOORT` in `achtergrond.mjs` (`achtergrond.mjs:39-41`).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `kantoor` | AI | `1000` | Met `kantoor.motor` aan: hooguit vijf items uit de wachtrij verwerken (chat, Board, concept, offerte, prijsaanvraag) en elke 60 s de meldronde (KTM-36, KTM-37, KTM-38). Niet onder `UREN_PG` | `kantoor/motor.mjs:1188-1207`, `server.mjs:1816` |
| `kantoor-opener` | regel | `2 * 60e3` | De opener van Chief klaarzetten en de bronnen warm houden; ook één keer 5 s na de start (KTM-21) | `server.mjs:1826-1830`, `server.mjs:1681-1683` |
| `board-tips` | AI | `15 * 60e3` | Met `board.tips` aan, op ma, wo en vr van 07:00 tot 12:00 één ronde van drie tips per dag (KTM-44). De taak claimt zijn periode vóór het model (`CLAIMT_PERIODE`) | `server.mjs:2254-2260`, `kantoor/tips.mjs:393-404`, `achtergrond.mjs:60` |

Geen taak, wel op de achtergrond binnen een verzoek:

| Wat | Vindplaats |
|---|---|
| De actiepunten uit meetingnotities: het model loopt na het antwoord op het verzoek door (KTM-30) | `kantoor/routes.mjs:307-321` |
| De dagzin (staat uit, KTM-24) | `kantoor/routes.mjs:110-114` |
| Het schaduwantwoord van Vraag DZT van oktober (staat uit; verplaatst naar ASS-50 in Assistent en gesprek, 21 december 2026) | `kantoor/vraag.mjs:178-182` |
