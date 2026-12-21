# Regels en ketens: achtergrondtaken

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `regels` | regel | `15 * 60e3`; één ronde 45 seconden na de start (`45_000`) | De regelronde: treffers openen, bijwerken en sluiten (RGL-02). Met de flag `regels` uit: `uit` | `server.mjs:2287-2289`, `achtergrond.mjs:44` |
| `keten-beantwoord` | regel | `5 * 60e3` | Mailstap op een beantwoord gesprek naar Te bevestigen (RGL-28). Met de flag `ketens.beantwoord` uit: `uit` | `server.mjs:1820-1825`, `achtergrond.mjs:41` |
| `keten-vanzelf` | regel | `5 * 60e3` | Twee rondes: wachtstap (RGL-29) en volgende stap (RGL-30); elk met de flag uit in de schaduw | `server.mjs:1833-1839`, `achtergrond.mjs:41` |

Geen eigen achtergrondtaak, wel automatisch: `sluitTodos` na Klaar in DZT Mail (RGL-31, `server.mjs:462-466`).

De taken lopen via het register `elke` (`server.mjs:1742-1743`, module Achtergrond en AI). Een ronde geeft een stand terug: de regelronde `uit`, `{ status: 'ok', … }` of `{ status: 'fout', code: 'definitie_ongeldig' }` (`regels/routes.mjs:60`, `regels/routes.mjs:92-93`); `keten-vanzelf` geeft `niet_gelezen`, `geen_sleutel` of `ok` (`server.mjs:1838`).
