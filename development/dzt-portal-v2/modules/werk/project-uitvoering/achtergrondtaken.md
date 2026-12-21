# Project-uitvoering: achtergrondtaken

**Module:** [Project-uitvoering](project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `voortgang` | regel | `60 * 60e3` | Vanaf 17:30 per bron één keer per dag: inlezen, met dagstatus ook status-PDF en mailvoorstel (PUI-06) | `server.mjs:2002-2006`, `voortgang/routes.mjs:211`; soort `achtergrond.mjs:47` |
| `ontvangst-push` | regel | `60e3` | Push bij Binnen aan projectleider en uitvoerder, hooguit 20 per ronde (PUI-40) | `server.mjs:2103-2106`, `ontvangst/ontvangst.mjs:233`; soort `achtergrond.mjs:43` |
| `licentie` | regel | `3600e3` | Na elkaar: het belletje bij afloop (PUI-48), de afloopmail (PUI-49), de licentieronde uit Gmail (PUI-41) | `server.mjs:2374-2384`; soort `achtergrond.mjs:47` |

Geen eigen taak, wel automatisch in deze module:

- De verzendmail (PUI-39) draait binnen de mailacties, per gesprek, als het beleid `ontvangst.verzendmail` schaduw of aan is (`mail/acties.mjs:343-350`).
- De Care-melding (PUI-50) draait in de supportintake en in de brug uit Linear (`werk/support.mjs:181`, `werk/spiegel.mjs:300-301`).
- De mails van het online akkoord (PUI-27) gaan met `setImmediate` na het antwoord van de route (`oplevering/akkoord.mjs:138`, `oplevering/akkoord.mjs:158`).
- Het mailvoorstel na de oplevering (PUI-22) draait in de route zelf (`oplevering/oplevering.mjs:265`).
