# SVC-55 Bijlagen ophalen uit Linear

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk bestand op `uploads.linear.app` dat een item noemt (in omschrijving, opmerkingen of als bijlage-object), één keer ophalen en in de database bewaren, zodat de links blijven werken als Linear weg is.
- **Stand in v1:** achter `werk`; ook na de overstap gaat het ophalen door (`werk/spiegel.mjs:337-343`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde met de Linear-sleutel, alleen GET (`werk/spiegel.mjs:128-131`).
- **Schermen:** geen; openen is SVC-08.
- **Routes, functie of taak:** `bijlagenVan` (`werk/spiegel.mjs:108-123`), `haalBijlagen` (`werk/spiegel.mjs:162-182`), `haalBijlage` (`werk/spiegel.mjs:129-146`), in `spiegelRonde` en `brugRonde`.
- **Regels:** een bestand per URL zonder query (`werk/kern.mjs:299-311`). De koppeling volgt wat het detail toont, ook een opmerking die in Linear weg is (`werk/spiegel.mjs:105-111`). Een bijlage-object dat een externe link is, hoort er niet bij (`werk/spiegel.mjs:112-113`). Hooguit 20 MB per bestand, ook zonder lengte van Linear (`werk/spiegel.mjs:125`, `werk/spiegel.mjs:132-142`; CHECK in `migraties/1045-werk-bijlagen.sql:16`). Hooguit vijf minuten per ronde (`werk/spiegel.mjs:126`, `werk/spiegel.mjs:166`). Nieuwe eerst; een mislukte download telt een poging met alleen een code (`werk/spiegel.mjs:164-179`). Definitief niet te halen: te groot meteen, of drie keer op rij dezelfde code 401, 403, 404, 410 of leeg (`werk/spiegel.mjs:148-154`). Alleen wat nog aan een item hangt (`werk/spiegel.mjs:160`, `werk/spiegel.mjs:165`). Een bestand wordt nooit gewist; de database geeft geen DELETE op `werkbijlage` (`migraties/1045-werk-bijlagen.sql:33-37`).
- **Gegevens:** schrijft `werkbijlage`, `werkbijlage_item`.
- **Toets:** `werk/toets.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bijlagenVan`, `haalBijlagen`, `haalBijlage`, `DEFINITIEF`, `BIJLAGE_MAX` | `werk/spiegel.mjs:108`, `werk/spiegel.mjs:162`, `werk/spiegel.mjs:129`, `werk/spiegel.mjs:154`, `werk/spiegel.mjs:125` |
| `uploadsIn`, `uploadSleutel` | `werk/kern.mjs:304`, `werk/kern.mjs:301` |
