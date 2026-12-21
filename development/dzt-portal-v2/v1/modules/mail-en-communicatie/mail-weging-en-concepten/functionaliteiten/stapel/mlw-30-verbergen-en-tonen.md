# MLW-30 Een concept verbergen en weer tonen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt een kaart uit de stapel, met Ongedaan. In Gmail blijft het concept staan.
- **Stand in v1:** aan (`mail/routes.mjs:820-823`). `[gecontroleerd]`.
- **Wie:** iedereen die de stapel ziet; de rij hoort bij de aanvrager (`mail/stapel.mjs:174-183`).
- **Schermen:** Command, knop Verberg en veeg naar links op de telefoon, met Ongedaan (`app.js:4823-4831`).
- **Routes, functie of taak:** `POST /api/v1/concepten/verberg` en `POST /api/v1/concepten/toon` (`mail/routes.mjs:820-823`); `verberg` en `toon` (`mail/stapel.mjs:174-183`).
- **Regels:** het id: letters, cijfers, `_` en `-`, hooguit 200 tekens, anders 400 (`mail/stapel.mjs:29-30`, `mail/routes.mjs:822`). Verbergen is idempotent (`ON CONFLICT DO NOTHING`, `mail/stapel.mjs:176`). De rij verdwijnt vanzelf als het concept niet meer in Gmail staat (MLW-29). Geen Idempotency-Key en geen audit (`mail/routes.mjs:820-823`).
- **Gegevens:** schrijft `mail_concept_verborgen` (`migraties/135-mail-concepten-stapel.sql:4-9`).
- **Toets:** `mail/toets.mjs:3207`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verberg`, `toon`, `geldigId` | `mail/stapel.mjs:174`, `mail/stapel.mjs:179`, `mail/stapel.mjs:30` |
