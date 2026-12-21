# SAM-08 Een aanvraag goedkeuren of afwijzen

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar klikt bij een gereviewde aanvraag op "Ja, publiceren" of "Nee". De stand wordt `goedgekeurd` of `afgewezen`.
- **Stand in v1:** aan; de route vraagt de vlag `codex.publicatie` niet (`codex/publicatie.mjs:36-46`). Met de vlag uit zegt het scherm dat het Ja wordt bewaard en dat er niets wordt gepubliceerd (`portaal/portaal.js:1592`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, niet het agent-account (`codex/publicatie.mjs:26`) en alleen met een geldige Access-identiteit van dezelfde persoon op hetzelfde verzoek: `ik.access` (`codex/publicatie.mjs:38`, `server.mjs:1595`). Een lokaal verzoek krijgt 403.
- **Schermen:** het portaal, `#feedback`, de knoppen in het blok van SAM-07 (`portaal/portaal.js:1595-1596`).
- **Routes, functie of taak:** `POST /api/codexpublicatie` met `{ id, sha, besluit }` (`codex/publicatie.mjs:36-46`).
- **Regels:** `id` is een geldig id, `besluit` is `ja` of `nee`, `sha` is veertig hexadecimale tekens, anders 400 (`codex/publicatie.mjs:39-40`). De wijziging slaagt alleen als `id` en `sha` bij elkaar horen en de stand `gereviewd` is; anders 409 met de vraag te herladen (`codex/publicatie.mjs:41-43`). Bij `ja` wordt `goedgekeurd_op` gezet (`codex/publicatie.mjs:41`). Audit: `codex.goedgekeurd` of `codex.afgewezen` op `codex_publicatie` (`codex/publicatie.mjs:44`). De wijziging en de audit lopen via `db.query`, niet via de verbinding van de mutatie (`codex/publicatie.mjs:41`, `codex/publicatie.mjs:44`). Het scherm zet de knop uit tijdens het verzoek, past de rij op het scherm aan en toont een melding (`portaal/portaal.js:1587-1591`).
- **Gegevens:** schrijft `codex_publicatie` en `audit_event`.
- **Toets:** `toets.mjs:256` (lokaal 403). Voor de geslaagde goedkeuring via Access en voor de 409 geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/codexpublicatie'` | `codex/publicatie.mjs:36` |
| Waar `ik.access` wordt gezet | `server.mjs:1595` |
| `besluit` in het scherm | `portaal/portaal.js:1587` |
