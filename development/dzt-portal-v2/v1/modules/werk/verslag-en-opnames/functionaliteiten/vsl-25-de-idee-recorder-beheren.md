# VSL-25 De idee-recorder beheren

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met een script op de server: een toestelsleutel maken of intrekken, de stand bekijken (toestellen, model, Drive en de laatste opnames, zonder tekst), mislukte opnames terug in de rij zetten en een opname op proef uitschrijven zonder iets weg te schrijven. Het script staat in `scripts/` en is in de indeling bij `uitrol-en-bewaking` gezet.
- **Stand in v1:** aan, als script (`package.json:148`, `npm run idee -- …`). `[gecontroleerd]`.
- **Wie:** wie het script op de server draait; het opent de database als eigenaar; de app-rol mag `idee_toestel` niet wijzigen (`scripts/idee.mjs:1`, `scripts/idee.mjs:32`, `migraties/971-idee.sql:24-25`).
- **Schermen:** geen; uitvoer in de terminal.
- **Routes, functie of taak:** `scripts/idee.mjs` met `stand`, `sleutel nieuw <label>`, `sleutel intrekken <id>`, `opnieuw`, `proef <bestand>` (`scripts/idee.mjs:2-6`, `scripts/idee.mjs:18-21`).
- **Regels:** een label van 1 tot 40 tekens; een id van hooguit negen cijfers (`scripts/idee.mjs:19-20`). Een nieuwe sleutel is 32 willekeurige bytes in base64url; alleen de SHA-256 gaat in `idee_toestel`; de sleutel wordt één keer getoond (`scripts/idee.mjs:35-38`). Intrekken zet `actief` op false (`scripts/idee.mjs:40`). `opnieuw` zet alle mislukte opnames op `wacht` met nul pogingen (`scripts/idee.mjs:43`). `proef` schrijft alleen uit en toont de tekst, zonder database (`scripts/idee.mjs:23-30`). De stand toont toestellen, of het Whisper-model er is, of Drive gekoppeld is en de laatste acht opnames met tijd, duur, status en fout (`scripts/idee.mjs:46-52`).
- **Gegevens:** schrijft `idee_toestel`, `idee_opname`; leest beide.
- **Toets:** `idee/toets.mjs:111` (het script).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het script | `scripts/idee.mjs:1-54` |
