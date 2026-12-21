# Verlof: flags en instellingen

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `verlof` | Verlof voor de eigenaar; zonder deze vlag ook geen verlof in Wie is waar | true | `migraties/1550-verlof.sql:54`; gelezen in `verlof/routes.mjs:143`, `verlof/routes.mjs:246` |
| `verlof.team` | Verlof voor iedereen in de kring (samen met `verlof`) | false | `migraties/1550-verlof.sql:55`; gelezen in `verlof/routes.mjs:143`, `verlof/routes.mjs:183` |

Zetten: `npm run verlof -- stand | team | eigenaar | uit` (`verlof/beheer.mjs:1-13`, `package.json:106`; VRL-16). In de proef zet `PROEF_VERLOF=1` beide aan (`scripts/proef.mjs:139-141`).

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Vrij boven het contract per week | 300 minuten | `verlof/routes.mjs:22` |
| Een dag | contracturen per week / 5 | `verlof/routes.mjs:31` |
| Verlofrecht wettelijk | 4 × de werkweek per jaar, naar rato | `verlof/routes.mjs:53` |
| Weken voor het overwerk | 8 | `verlof/routes.mjs:139` |
| `van` van een aanvraag | 366 dagen terug tot 550 dagen vooruit | `verlof/routes.mjs:97` |
| Vakantie: `tot` | hooguit 60 dagen na `van` | `verlof/routes.mjs:103`, `migraties/1550-verlof.sql:34` |
| Vrije uren | kwartieren, minstens 15, hooguit 1440 minuten | `verlof/routes.mjs:99`, `verlof/routes.mjs:111` |
| Notitie | hooguit 500 tekens | `verlof/routes.mjs:96`, `migraties/1550-verlof.sql:28` |
| `jaar` in `GET` | 2026 tot en met 2100 | `verlof/routes.mjs:177` |
| Jaarkiezer in het scherm | 2026 tot volgend jaar | `urenapp/urenapp.js:1577` |
| Halve dag in Wie is waar | ochtend tot 12:30, middag vanaf 12:30 | `verlof/routes.mjs:247` |
| Titel en sleutel van het belletje | 300 en 80 tekens | `verlof/routes.mjs:168` |
| `contract_min` | 60 tot 3600 (database en HR-route) | `migraties/1550-verlof.sql:12`, `hr/kern.mjs:44` |
| `verlofrecht_min` | 0 tot 200000 (database en HR-route) | `migraties/1550-verlof.sql:13`, `hr/kern.mjs:45` |

## Op het toestel

Niets: `/api/verlof` staat niet in de kopie of de wachtrij van de Uren-app (`urenapp/offline.js:25-30`). Het gekozen jaar staat alleen in het geheugen van het scherm (`st.verlofJaar`, `urenapp/urenapp.js:1574-1576`).
