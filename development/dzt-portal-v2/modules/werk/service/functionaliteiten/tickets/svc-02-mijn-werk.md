# SVC-02 Mijn werk

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het eigen open werk van de ingelogde persoon: tickets in Nu, Wacht en Later, de eigen projecttaken per project, de eigen dev-items, Wacht op jou en de open verzoeken om een update. Het scherm toont één zin, tegels die filteren, kaarten op urgentie en de knop Volgende.
- **Stand in v1:** achter `werk` (`werk/routes.mjs:312`). Het eerste scherm van de Werk-schil, behalve op `projecten.` (`werk/scherm.js:4994`). `[gecontroleerd]`.
- **Wie:** iedereen met toegang (SVC-01); altijd het eigen werk, ook voor het team (`werk/routes.mjs:310-313`).
- **Schermen:** `#mijn` (`werk/scherm.js:405-451`), met de timerkaart (`werk/scherm.js:281-301`) en de kaart Update gevraagd (`werk/scherm.js:417-420`).
- **Routes, functie of taak:** `GET /api/mijnwerk` (`werk/routes.mjs:311-314`) via `mijnWerk` (`werk/routes.mjs:70-86`) en `mijnWerkUit` (`werk/kern.mjs:231-255`); het scherm leest ook `GET /api/werk?filter=mijn` (`werk/scherm.js:406`), `GET /api/werkupdates` (module projecten) en het seizoen.
- **Regels:** alleen open items van soort ticket en dev; een taak uit Linear telt niet (`werk/routes.mjs:76-77`). Groep Nu = bezig, review, urgent of deadline vandaag of eerder; Wacht = status wacht; Later = de rest (`werk/kern.mjs:128-133`). Per groep op prioriteit, 0 als laatste, dan deadline (`werk/kern.mjs:249-251`). Projecttaken: niet klaar, van een project dat niet afgerond is (`werk/routes.mjs:79-83`). Wacht op jou: open tickets op jouw naam waar een ander mens je iets vroeg of toewees en waar je daarna niets op deed, pas vanaf 4 november 2026 (`werk/lezers.mjs:138-155`). Een partner krijgt geen melding geen servicecontract (`werk/routes.mjs:313`). Het scherm kleurt rood bij urgent of meer dan 7 dagen te laat en amber bij hoog of tot 7 dagen te laat (`werk/scherm.js:368`); zonder deadline staat er hoe lang het ticket open is (`werk/scherm.js:374-381`). Niets open geeft een eindscherm (`werk/scherm.js:424-427`).
- **Gegevens:** leest `werkitem`, `projectstap`, `project`, `projectfase`, `klant`, `care_contract`, `werkbericht`, `gebruiker`.
- **Toets:** `werk/toets.mjs` (groep); `werk/toets-dev.mjs` (dev in Mijn werk); `werk/toets-geencontract.mjs`.
- **Zekerheid:** `[gecontroleerd]`; wat de toetsen precies beweren is niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mijnWerk`, `'GET /api/mijnwerk'` | `werk/routes.mjs:70`, `werk/routes.mjs:311` |
| `mijnWerkUit`, `groep` | `werk/kern.mjs:231`, `werk/kern.mjs:128` |
| `wachtOpJou` | `werk/lezers.mjs:139` |
| `mijn`, `prioKaart`, `volgendeDoel` | `werk/scherm.js:405`, `werk/scherm.js:382`, `werk/scherm.js:399` |
