# KNS-35 Kennisbank: bewijs (cases)

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** cases en referenties met een titel, een scope (naam en case, alleen logo, geanonimiseerd, nog niets) en een status (vrijgegeven, toestemming nodig, intern, NDA, onbevestigd).
- **Stand in v1:** achter de flag `salesapp` (beginwaarde false, `migraties/1030-salesapp.sql:6-8`; `acquisitie/routes.mjs:27`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar), nooit het agent-account; anders 404 (`acquisitie/routes.mjs:27`). Het scherm toont dan "Acquisitie is alleen voor de eigenaar." (`salesapp/salesapp.js:396`).
- **Schermen:** DZT Sales › Acquisitie, kaart Kennisbank, deel Bewijs (`salesapp/salesapp.js:457-459`, `salesapp/salesapp.js:469-475`). Het invoerveld heeft een voorbeeld met een bedrijfsnaam (`salesapp/salesapp.js:457`, namen niet overgenomen).
- **Routes, functie of taak:** `GET /api/acquisitie`, het deel `bewijs` (`acquisitie/routes.mjs:51`); `POST /api/acquisitie` met `bewijs` (`acquisitie/routes.mjs:128-137`) of `bewijsStatus { id, status, scope }` (`acquisitie/routes.mjs:138-144`); `keurBewijs` (`acquisitie/kern.mjs:137-145`).
- **Regels:** titel 2 tot 120 tekens en uniek (anders 409); toelichting tot 500 tekens; bron een https-link (`acquisitie/kern.mjs:137-145`, `acquisitie/routes.mjs:132-134`). Een nieuwe case is altijd onbevestigd (`migraties/1065-acquisitie.sql:28`, `acquisitie/kern.mjs:136`). Status en scope zet alleen `bewijsStatus`, met `status_op` (`acquisitie/routes.mjs:139-141`). Audit `acquisitie.bewijs` en `acquisitie.bewijsstatus` (`acquisitie/routes.mjs:135`, `acquisitie/routes.mjs:143`). Het scherm kan alleen een titel invoeren, geen scope, toelichting of bron (`salesapp/salesapp.js:458`). De kolom `klant_id` wordt gelezen maar door geen gelezen code gezet (`acquisitie/routes.mjs:51`, `migraties/1065-acquisitie.sql:26`).
- **Gegevens:** schrijft en leest `acquisitie_bewijs`; leest `klant`; schrijft `audit_event`.
- **Toets:** `acquisitie/toets.mjs:116`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurBewijs`, `BEWIJS_SCOPE`, `BEWIJS_STATUS` | `acquisitie/kern.mjs:137`, `acquisitie/kern.mjs:13`, `acquisitie/kern.mjs:14` |
