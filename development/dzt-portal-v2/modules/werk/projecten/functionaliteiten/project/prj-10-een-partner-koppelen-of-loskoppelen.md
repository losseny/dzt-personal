# PRJ-10 Een partner koppelen of loskoppelen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een extern account met de rol partner aan een project hangen of eraf halen. Een gekoppelde partner ziet dat project in Projecten: taken, opmerkingen en documentatie.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:455`).
- **Wie:** `werk.beheren` (`werk/projecten.mjs:456`). De partner zelf komt alleen langs de routes in `PARTNER_ROUTES` (`server.mjs:338-344`).
- **Schermen:** Werk, projectpagina, kaart Partners met een vinkje per partner (`partnerKaart`, `werk/scherm.js:2289-2296`); alleen als de pagina `partners` meekreeg (`werk/projecten.mjs:392-393`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/partner` (`werk/projecten.mjs:454-464`).
- **Regels:** `gebruiker_id` en `gekoppeld` (boolean) zijn verplicht (`werk/projecten.mjs:457`); het project moet bestaan (`werk/projecten.mjs:458`); alleen een actief account met de rol partner (`werk/projecten.mjs:459`). Koppelen is idempotent (`ON CONFLICT DO NOTHING`, `werk/projecten.mjs:460`). Audit `project.partner_erbij` of `project.partner_weg` alleen als er iets veranderde (`werk/projecten.mjs:462`).
- **Gegevens:** schrijft `project_partner`, `audit_event`; leest `gebruiker`, `project`.
- **Toets:** `werk/toets-partner.mjs` (in de keten).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/partner'`, `isPartnerVan`, `partnerProjecten` | `werk/projecten.mjs:454`, `werk/partner.mjs` |
| `PARTNER_ROUTES`, `partnerMag` | `server.mjs:341-344` |
