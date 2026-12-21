# PUI-35 Een licentie binnen zonder foto

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een digitale inkoopregel (licentie, Care Plus, abonnement) gaat met één tik op binnen, zonder foto.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** zoals PUI-34.
- **Schermen:** knop Binnen (licentie ontvangen) en het label Digitaal op `/onderweg` (`ontvangst/scherm.js:20-28`, `ontvangst/scherm.js:50-54`).
- **Routes, functie of taak:** `POST /api/ontvangstbinnen` met alleen `stap_id` (`ontvangst/ontvangst.mjs:157`, `ontvangst/ontvangst.mjs:167`).
- **Regels:**
  - Zonder foto alleen als `isDigitaal` de regel herkent: licentie, Care Plus, MCPL, XPCO, SLC, subscription of abonnement, zonder hardwarewoord (`ontvangst/ontvangst.mjs:167`, `orders/inkoopstatus.mjs:49-53`).
  - De database staat binnen zonder foto toe (`migraties/1261-ontvangst-digitaal.sql:7-13`).
  - Het scherm zegt dat de orderbevestiging in de mail hem meestal al op binnen zet (`ontvangst/scherm.js:20`, `ontvangst/scherm.js:52`).
- **Gegevens:** zoals PUI-34.
- **Toets:** `ontvangst/toets.mjs:141`, `ontvangst/toets.mjs:149`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isDigitaal`, `digitaalKnop` | `orders/inkoopstatus.mjs:49`, `ontvangst/scherm.js:21` |
