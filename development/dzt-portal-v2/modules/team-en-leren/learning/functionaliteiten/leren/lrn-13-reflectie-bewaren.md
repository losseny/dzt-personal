# LRN-13 Het reflectie-antwoord bewaren

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een stuk staan twee of drie reflectievragen; de stagiair schrijft één antwoord dat alleen hijzelf ziet. Staat er al een antwoord, dan is het tekst achter de knop Mijn reflectie, met Aanpassen.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** alleen de stagiair zelf; ook de eigenaar niet (RLS `zelf` op `learning.antwoord`, `migraties/961-learning.sql:157-159`).
- **Schermen:** `#stuk/<id>`, kaart Reflectie (`learning.js:125-141`, `learning.js:564`).
- **Routes, functie of taak:** `POST /api/learning` met `antwoord` (`learning/routes.mjs:456-461`); ook mee met `gelezen` (LRN-12).
- **Regels:** hooguit 4000 tekens (`learning/routes.mjs:458`, `migraties/961-learning.sql:69`). Eén antwoord per stuk; opnieuw bewaren overschrijft (`learning/routes.mjs:429-430`). Bij meekijken en in de stand per stagiair wordt het antwoord niet gelezen (`learning/routes.mjs:192`, `learning/routes.mjs:226`).
- **Gegevens:** schrijft `learning.antwoord`.
- **Toets:** `learning/toets.mjs:383`, `learning/toets.mjs:388` (RLS rechtstreeks).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'antwoord'`, `antwoord` | `learning/routes.mjs:456`, `learning/routes.mjs:429` |
| `reflectieBlok` | `learning.js:125` |
