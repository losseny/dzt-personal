# Mail-weging-en-concepten: achtergrondtaken

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `mail-weging` | ai | `60_000` | `weegRonde` (MLW-01 tot MLW-06), `actieRonde` (MLW-09 tot MLW-13), de uitvoerder `voerActiesUit` en de vraag-push (andere modules), `wachtRonde` (MLW-41) en `conceptRonde` (MLW-21), na elkaar; de stand is de eerste stap die niets opleverde | `server.mjs:1896-1919`, `achtergrond.mjs:39`, `achtergrond.mjs:73-76` |
| `mail-concept-opdracht` | ai | `2 * 60e3` | Vastgelopen opdrachten op mislukt; dan hooguit één opdracht die nog op bezig staat, met de Gmail-koppeling (MLW-23) | `server.mjs:1857-1863`, `achtergrond.mjs:39` |
| `mail-samenvatting` | ai | `2 * 60e3` | `samenvatRonde` (MLW-42) | `server.mjs:1887`, `achtergrond.mjs:38-46` |
| `mail-stil` | regel | `30 * 60e3` | `stilRonde` zonder VAPID-sleutels: werkitems Opvolgen, geen push (MLW-43) | `server.mjs:2041-2047`, `achtergrond.mjs:42` |
| `conceptkopie-opruimen` | regel | `3600e3` | `wisOudeKopieen` (MLW-38) | `server.mjs:2221`, `achtergrond.mjs:44` |

- De inventaris noemt `mail-weging` ook op `achtergrond.mjs:348`; daar staat een toets binnen `achtergrond.mjs`, geen tweede taak (`achtergrond.mjs:341-351`).
- De taak `mail-weging` logt alleen een stand die iets deed (`server.mjs:1898`, `server.mjs:1904`, `server.mjs:1910`, `server.mjs:1912`).
- De taak `mail-concept-opdracht` liep tot 20 december 2026 elke 15 seconden (`server.mjs:1858`).
- Geen eigen taak, maar een tik in de rondes: de pauze van de weging na een modelfout (`mail/weging.mjs:450`) en van de samenvatting als het model weg is (`mail/samenvatting.mjs:131`) staan in het geheugen van het proces.
- De taken `mail-sync`, `mail-filter`, `mail-planblok`, `mail-ronde`, `mail-koppelregel`, `mail-projectlog`, `mail-projectbijlage` en `handtekening` staan bij mail-kern en mail-naar-werk.
