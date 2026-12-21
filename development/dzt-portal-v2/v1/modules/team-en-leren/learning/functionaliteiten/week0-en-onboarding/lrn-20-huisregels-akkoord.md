# LRN-20 De huisregels: Gelezen en akkoord

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het onderdeel huisregels van Week 0 sluit af met de knop Gelezen en akkoord; de datum wordt vastgelegd en het punt huisregels van de onboarding-checklist vinkt zichzelf af.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de nieuwe collega zelf (`learning/routes.mjs:482`).
- **Schermen:** `#week0/huisregels` (`learning.js:538-539`).
- **Routes, functie of taak:** `POST /api/learning` met `akkoord` (`learning/routes.mjs:481-488`).
- **Regels:** het verzoek heeft geen velden; pas na een goed antwoord op de checkvraag van de huisregels, anders 409 (`learning/routes.mjs:482-484`). De eerste datum blijft (`coalesce`, `learning/routes.mjs:485`). Het onboardingpunt `huisregels` leest de server uit `akkoord_op`, niet uit een klik (`learning/welkom.mjs:87`, `learning/routes.mjs:182`). Zonder akkoord na drie werkdagen staat "Huisregels nog niet bevestigd" bij waar het vastloopt (`learning/routes.mjs:164`).
- **Gegevens:** schrijft `learning.week0.akkoord_op`, `learning.dagtaak`.
- **Toets:** `learning/toets.mjs:449`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'akkoord'` | `learning/routes.mjs:481` |
| `week0Af` | `learning/dagplan.mjs:23` |
