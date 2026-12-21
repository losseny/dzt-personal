# LRN-21 De onboarding-checklist afvinken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per nieuwe persoon een vaste lijst met taken (accounts, laptop, kluis, toegang en meer), met wie het doet en een uitleg. De eigenaar of de begeleider vinkt af of zet terug. Het systeem maakt nergens accounts aan en zet geen wachtwoorden.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de eigenaar of de begeleider, nooit bij zichzelf en nooit de agent (`learning/routes.mjs:543`, RLS `team`, `migraties/961-learning.sql:174-176`).
- **Schermen:** per stagiair in `#overzicht`, blok Onboarding (`learning.js:839-842`).
- **Routes, functie of taak:** `POST /api/learning` met `vink` (`learning/routes.mjs:542-550`); `ONBOARDING` (`learning/welkom.mjs:77-88`).
- **Regels:** het punt moet in `ONBOARDING_IDS` staan; het punt huisregels (`vanzelf`) kan niet met de hand (`learning/routes.mjs:544-545`). De persoon moet een profiel hebben (`learning/routes.mjs:546`). Afvinken legt vast wie en wanneer; terugzetten wist de datum (`learning/routes.mjs:547-548`, `migraties/961-learning.sql:139`). Bij elk punt staat wie het doet, met een naam (`learning/welkom.mjs:78-87`; namen niet overgenomen).
- **Gegevens:** schrijft `learning.onboarding`.
- **Toets:** `learning/toets.mjs:461`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ONBOARDING`, `ONBOARDING_IDS` | `learning/welkom.mjs:77`, `learning/welkom.mjs:89` |
| `case 'vink'` | `learning/routes.mjs:542` |
