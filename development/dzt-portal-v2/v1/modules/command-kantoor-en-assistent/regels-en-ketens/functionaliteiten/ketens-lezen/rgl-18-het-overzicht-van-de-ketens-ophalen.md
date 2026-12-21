# RGL-18 Het overzicht van de ketens ophalen

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar haalt de zakelijke ketens van vandaag op, met per keten de volgende stap en de kleur. Wacht de klant in het mailgesprek, dan komt het tijdstip van zijn laatste bericht erbij.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: `cc.eigenaar` en het e-mailadres van de eigenaar, anders 403 (`ketens/routes.mjs:68`, `ketens/routes.mjs:101`).
- **Schermen:** het scherm Ketens (`app.js:8509`); Open en Vandaag lezen dezelfde route (`app.js:7903`, `app.js:7950`).
- **Routes, functie of taak:** `GET /api/ketens` zonder `stand` (`ketens/routes.mjs:100-122`, het deel vanaf regel 114).
- **Regels:**
  - Antwoord: `gelezen`, bij een lezing `bijgewerkt` (de laatste geslaagde lezing), `ketens` en `schrijven` (of er een schrijfsleutel is) (`ketens/routes.mjs:120-121`).
  - `laatsteInkomend` per keten uit `klantWachtSinds` (module Mail), op het gesprek van de volgende stap of anders van de keten; een fout geeft een lege lijst en een code in het log (`ketens/routes.mjs:115-118`, `ketens/routes.mjs:16`).
- **Gegevens:** rijen uit RGL-16; via `klantWachtSinds` de maildata (niet gelezen in deze module).
- **Toets:** `ketens/toets.mjs:88` (toegang: alleen de eigenaar).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ketens'`, `alleenEigenaar` | `ketens/routes.mjs:100`, `ketens/routes.mjs:68` |
