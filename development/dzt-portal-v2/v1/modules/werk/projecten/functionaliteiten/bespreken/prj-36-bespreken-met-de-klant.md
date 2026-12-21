# PRJ-36 Bespreken met de klant (presentatiemodus)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een scherm voor de klant met de open taken die op Bespreken met klant staan, één per scherm, in het Engels. Per punt de tekst voor de klant, de afspraken die er al bij staan, een veld om een afspraak te noteren en de knop Discussed. Aan het eind een samenvatting. Bladeren met pijltjes, spatie of vegen; Esc stopt; N toont of verbergt de interne titel en omschrijving.
- **Stand in v1:** aan achter de vlag `werk`; geen eigen vlag.
- **Wie:** het team en een partner van het project (`werk/scherm.js:4995`, `werk/scherm.js:4993`). De tekst voor de klant bewerken: het team of de partner (`werk/scherm.js:3500`). Een afspraak gaat voor het team ook in de meeting van vandaag; voor een partner alleen als projectnotitie (`werk/scherm.js:3530-3531`).
- **Schermen:** Werk, `#bespreken/<id>` (`bespreekModus`, `werk/scherm.js:3469-3578`); de knop "Bespreken met klant (n)" op de projectpagina als er open punten zijn (`werk/scherm.js:2173`, `werk/scherm.js:2211`). Bespreken en de tekst voor de klant zet je in het taakvenster (`werk/scherm.js:4199-4203`). De plek van de meeting onthoudt het toestel per project in `localStorage` (`werk/scherm.js:3486-3487`, `werk/scherm.js:3545`).
- **Routes, functie of taak:** geen eigen route. Het scherm gebruikt `GET /api/werkprojecten/:id`, `GET` en `POST /api/projectstappen/:id/opmerkingen` (een afspraak is een opmerking "Besproken met de klant (<waar>): <tekst>"), `PUT /api/projectstappen/:id` (`bespreek_tekst`, `bespreken: false`) en `POST /api/projectmeetings/:id/afspraak` of `POST /api/projectnotities/:id` (`werk/scherm.js:3470`, `werk/scherm.js:3480-3485`, `werk/scherm.js:3506`, `werk/scherm.js:3525-3532`, `werk/scherm.js:3538`).
- **Regels:**
  - Alleen taken met `bespreken` en niet klaar (`werk/scherm.js:3475`); intern staat bij het openen altijd uit (`werk/scherm.js:3471`).
  - Bespreken en de tekst voor de klant (hooguit 300 tekens) zet het team of de partner (`werk/projecten.mjs:847-850`).
  - Mislukt de meeting of de notitie, dan staat de afspraak toch bij de taak en zegt een melding dat (`werk/scherm.js:3532`).
- **Gegevens:** via de routes `projectstap`, `projectstap_opmerking`, `notitie`, `projectnotitie`.
- **Toets:** `werk/toets-partner.mjs`; het scherm zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bespreekModus`, `puntKop`, `teken` | `werk/scherm.js:3469`, `werk/scherm.js:3497`, `werk/scherm.js:3516` |
| `bespreken`, `bespreek_tekst` in de PUT | `werk/projecten.mjs:847-850` |
