# Mail-kern: achtergrondtaken

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Soort uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `mail-sync` | regel | `15_000`; tussen 00:00 en 06:00 hooguit eens per `60e3` | Verzonden aanvullen plaatsen, de sync-ronde over hooguit 5 mailboxen, daarna de vaste regels over hooguit 500 gesprekken. Stopt bij `mail.gmail` uit of zonder inrichting | `server.mjs:1843-1856`, `mail/gmail-dienst.mjs:53-77`, `mail/regels.mjs:93` |
| `mail-filter` | regel | `60e3` | Het mailfilter over hooguit 500 gesprekken zonder filter of met een nieuwere versie; rekent altijd | `server.mjs:1885`, `mail/filter.mjs:30-48` |
| `handtekening` | regel | 20 s na de start, daarna `24 * 3600e3` | De handtekening van de eigenaar uit Gmail als standaard; niet met `UREN_PG` | `server.mjs:2262-2271`, `gmail.mjs:50-82` |

Geen achtergrondtaak, maar wel automatisch bij elke opvraag van de werklijst: `volgVerstuurd` en `volgGmailConcepten` (`mail/werklijst.mjs:324`, `mail/werklijst.mjs:332`; MLK-42).

De mailtaken `mail-concept-opdracht`, `mail-ronde`, `mail-koppelregel`, `mail-projectlog`, `mail-samenvatting`, `mail-projectbijlage`, `mail-weging`, `mail-planblok` en `mail-stil` horen bij de andere mailmodules (`server.mjs:1859-1919`, `server.mjs:2043`, zie [koppelingen](koppelingen.md)).
