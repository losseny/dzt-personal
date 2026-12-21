# RNK-07 Een sleutel aanmaken

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server maakt een beheerder met een script een nieuwe sleutel met een label. Het script toont één keer het volledige
  webhookadres om in Rinkel in te stellen; in de database komt alleen de hash.
- **Stand in v1:** aan; alleen met `npm run rinkel -- sleutel nieuw <label>` (`package.json:70`, `scripts/rinkel.mjs:3`).
- **Wie:** wie op de server het script draait; het script werkt als de databaserol eigenaar (`scripts/rinkel.mjs:1`, `scripts/rinkel.mjs:16`).
  De app zelf kan geen sleutel maken (`migraties/1082-rinkel.sql:21-22`).
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `scripts/rinkel.mjs:18-23`.
- **Regels:**
  - Het label is 1 tot en met 40 tekens (`scripts/rinkel.mjs:12`, `migraties/1082-rinkel.sql:6`).
  - De sleutel is 32 willekeurige bytes in base64url (`scripts/rinkel.mjs:19`); dat past op het patroon van 43 tekens in `PAD`
    (`rinkel/routes.mjs:14`).
  - Opgeslagen wordt de SHA-256 (32 bytes, uniek) (`scripts/rinkel.mjs:20`, `migraties/1082-rinkel.sql:7`, `locatie/kern.mjs:58`).
  - Het adres is `https://<PUBLIEK>/api/rinkel/<sleutel>` met een vaste host in het script, gelijk aan `PUBLIEK` in `server.mjs`
    (`scripts/rinkel.mjs:8`, `scripts/rinkel.mjs:22`, `server.mjs:226`). Het script zegt het adres in Rinkel te zetten bij "incoming call" én
    "call start", met `Content-Type application/json` (`scripts/rinkel.mjs:21-22`).
  - Daarna toont het script de stand (RNK-09) (`scripts/rinkel.mjs:28-32`).
- **Gegevens:** schrijft `rinkel_sleutel`.
- **Toets:** geen toets van het script gevonden; de toets maakt sleutels zelf als eigenaar (`rinkel/toets.mjs:36-38`) en toetst dat de app het
  niet kan (`rinkel/toets.mjs:40`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sleutel nieuw` | `scripts/rinkel.mjs:18` |
| `PUBLIEK` in het script | `scripts/rinkel.mjs:8` |
