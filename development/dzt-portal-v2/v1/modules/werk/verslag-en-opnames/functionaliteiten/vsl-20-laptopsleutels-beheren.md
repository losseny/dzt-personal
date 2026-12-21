# VSL-20 Laptopsleutels beheren

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server maakt een beheerder met een script een sleutel voor een laptop, trekt hem in of bekijkt de stand (laptops en de laatste notities, zonder tekst). Het script staat in `scripts/` en is in de indeling bij `uitrol-en-bewaking` gezet.
- **Stand in v1:** aan, als script (`package.json:155`, `npm run stemnotitie -- …`). `[gecontroleerd]`.
- **Wie:** wie het script op de server draait; het opent de database als eigenaar; de app-rol mag geen sleutel invoegen (`scripts/stemnotitie.mjs:1`, `scripts/stemnotitie.mjs:16`, `migraties/1040-stemnotitie.sql:38-39`).
- **Schermen:** geen; uitvoer in de terminal.
- **Routes, functie of taak:** `scripts/stemnotitie.mjs` met `stand`, `sleutel nieuw <label>`, `sleutel intrekken <id>` (`scripts/stemnotitie.mjs:2-4`, `scripts/stemnotitie.mjs:12-14`).
- **Regels:** een label van 1 tot 40 tekens; een id van hooguit negen cijfers (`scripts/stemnotitie.mjs:12-13`). Een nieuwe sleutel is 32 willekeurige bytes in base64url; alleen de SHA-256 gaat in `stem_toestel`; de sleutel wordt één keer getoond (`scripts/stemnotitie.mjs:21-24`). De sleutel komt op de gebruiker met het e-mailadres uit `DZT_EIGENAAR` of een vast adres in de code (namen niet overgenomen, `scripts/stemnotitie.mjs:9`, `scripts/stemnotitie.mjs:19-20`). Intrekken zet `actief` op false (`scripts/stemnotitie.mjs:26`). De stand toont laptops met id, label en ingetrokken; daarnaast de laatste acht notities met tijd, status, fout en poging (`scripts/stemnotitie.mjs:29-33`).
- **Gegevens:** leest `gebruiker`, `stem_notitie`; schrijft `stem_toestel`.
- **Toets:** `stemnotitie/toets.mjs:71` (het script maakt de sleutels).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het script | `scripts/stemnotitie.mjs:1-35` |
| `sleutelHash` | `locatie/kern.mjs:58` |
