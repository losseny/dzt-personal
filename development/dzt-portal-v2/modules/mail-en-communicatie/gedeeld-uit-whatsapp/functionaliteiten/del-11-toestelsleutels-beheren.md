# DEL-11 Toestelsleutels maken, intrekken en de stand tonen

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server maakt de beheerder met een script een sleutel voor een toestel (de iPhone), trekt hij een sleutel in of ziet hij de toestellen en het aantal berichten per status.
- **Stand in v1:** aan, als script `npm run deel` (`package.json:149`, `scripts/deel.mjs`). `[gecontroleerd]`.
- **Wie:** wie het script op de server draait; het script opent de database als eigenaar (`scripts/deel.mjs:1`, `scripts/deel.mjs:16`). De runtime van de app kan geen sleutel maken (`migraties/1152-deel.sql:27`, `deel/toets.mjs:51`).
- **Schermen:** geen scherm; de opdrachtregel (`scripts/deel.mjs:2-4`).
- **Routes, functie of taak:** `scripts/deel.mjs` met `stand`, `sleutel nieuw <label>` en `sleutel intrekken <id>` (`scripts/deel.mjs:9-14`).
- **Regels:**
  - Een andere aanroep geeft de gebruiksregel en code 1 (`scripts/deel.mjs:11-14`). Het label is 1 tot 40 tekens (`scripts/deel.mjs:12`, `migraties/1152-deel.sql:7`).
  - Nieuw: 32 willekeurige bytes als base64url, in de database alleen de SHA-256; de sleutel wordt één keer getoond (`scripts/deel.mjs:18-22`, `migraties/1152-deel.sql:8`).
  - Intrekken zet `actief` op false; een onbekend id geeft code 1 (`scripts/deel.mjs:23-25`).
  - De stand toont per toestel id, label en of hij is ingetrokken; daarnaast per status het aantal berichten; nooit een sleutel of tekst (`scripts/deel.mjs:27-30`, `deel/toets.mjs:178-180`).
- **Gegevens:** schrijft en leest `deel_toestel`; leest `deelbericht` (tellingen).
- **Toets:** `deel/toets.mjs:58-67`, `deel/toets.mjs:178-180`.
- **Zekerheid:** `[gecontroleerd]`. Het bestand staat in `scripts/` en is volgens de indeling van `uitrol-en-bewaking`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het script | `scripts/deel.mjs:9` |
| `npm run deel` | `package.json:149` |
