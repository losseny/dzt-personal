# KTM-06 Rechten per medewerker en de meting

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per medewerker en per actie zet de eigenaar of de medewerker die actie mag voorstellen (`voorstellen`) of niet (`uit`). Ernaast staat hoe vaak hij ja, ja met aanpassing of nee zei.
- **Stand in v1:** aan. Er is geen stand `zelf` meer: een oude `zelf` telt als voorstellen (`kantoor/kern.mjs:469`, `kantoor/kern.mjs:476-478`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** `rechten` in elk paneel (`app.js:10525-10535`).
- **Routes, functie of taak:** `POST /api/kantoor {recht: {medewerker, actie, stand}}` (`kantoor/routes.mjs:500-507`); `GET /api/kantoor`, velden `rechten`, `actieStanden`, `acties` en `meting` (`kantoor/routes.mjs:459`, `kantoor/routes.mjs:461-472`, `kantoor/routes.mjs:490-492`).
- **Regels:** alleen paren uit `ACTIES` met een medewerker uit `wie` en een stand uit `STANDEN` (`isRecht`, `kantoor/kern.mjs:471`). Geen rij betekent voorstellen (`kantoor/kern.mjs:473-480`). De lijst `ACTIES` en wie welke heeft (`kantoor/kern.mjs:441-465`); `klaar` heeft niemand (`kantoor/kern.mjs:449`). Een les en een opvolgconcept zijn geen recht en staan altijd als knop (`kantoor/motor.mjs:451-453`). De meting telt per medewerker per actie, een reeks per onderdeel, alleen besluiten met `ja` of `nee` gezet; een nieuwe mail telt onder `concept` (`kantoor/routes.mjs:463-471`, `kantoor/motor.mjs:444`). Audit `kantoor.recht` (`kantoor/routes.mjs:505`).
- **Gegevens:** schrijft `kantoor_recht`; leest `kantoor_bericht`.
- **Toets:** `kantoor/toets.mjs:115`, `kantoor/toets.mjs:918`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ACTIES`, `STANDEN`, `isRecht`, `standen`, `magKnop`, `RECHT_VAN` | `kantoor/kern.mjs:441`, `kantoor/kern.mjs:469`, `kantoor/kern.mjs:471`, `kantoor/kern.mjs:473`, `kantoor/motor.mjs:452`, `kantoor/motor.mjs:444` |
