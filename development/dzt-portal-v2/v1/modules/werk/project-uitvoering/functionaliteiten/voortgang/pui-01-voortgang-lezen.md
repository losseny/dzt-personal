# PUI-01 Voortgang van een project lezen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het vak Voortgang op de projectpagina toont de items van een project met een stand per item (open, bezig, ok, n.v.t.), tellingen per stand en per groep, de onderdelen die nog nodig zijn, de bron en de laatste fout.
- **Stand in v1:** achter de flag `voortgang` (beginwaarde true, `migraties/1316-voortgang.sql:38`); zonder de vlag 404 (`voortgang/routes.mjs:144`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, geen agent, stagiair, partner of klant (`voortgang/routes.mjs:144`). Contactpersonen in het antwoord alleen voor wie mag beheren (`voortgang/routes.mjs:160`).
- **Schermen:** vak `voortgangBlok` op de projectpagina (`werk/scherm.js:3684-3711`), alleen in de volledige weergave en niet voor een partner (`werk/scherm.js:2247`). Het vak verdwijnt als er geen bron, geen items en geen beheerrecht is, of als de route faalt (`werk/scherm.js:3687`, `werk/scherm.js:3710`).
- **Routes, functie of taak:** `GET /api/voortgang/:id` (`voortgang/routes.mjs:155-161`).
- **Regels:**
  - Het antwoord geeft de bron, of de items uit Documentatie komen (`portaal`), de items, de samenvatting, `mag_beheer`, het aantal items dat niet meer in de sheet staat en de contactpersonen (`voortgang/routes.mjs:158-160`).
  - Beheer is de eigenaar of de projectleider (`voortgang/routes.mjs:146`).
  - De samenvatting telt per stand en per groep en geeft de items met onderdelen die nog niet ok zijn (`voortgang/voortgang.mjs:71-81`).
  - Het vak toont de notitie van een item aan het team (`werk/scherm.js:3705`); de notitie is volgens het commentaar intern (`voortgang/voortgang.mjs:7`).
  - Een onbekend project geeft 404 (`voortgang/routes.mjs:145`).
- **Gegevens:** leest `voortgang_bron`, `voortgang_rij`, `projectdoc_punt`, `project`, `klant`, `klant_contact`.
- **Toets:** `voortgang/toets.mjs:102` (lezen en beheer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/voortgang/:id'`, `team`, `beheer`, `bronVan` | `voortgang/routes.mjs:155`, `voortgang/routes.mjs:144`, `voortgang/routes.mjs:146`, `voortgang/routes.mjs:148` |
| `samenvatting` | `voortgang/voortgang.mjs:71` |
| `voortgangBlok` | `werk/scherm.js:3684` |
