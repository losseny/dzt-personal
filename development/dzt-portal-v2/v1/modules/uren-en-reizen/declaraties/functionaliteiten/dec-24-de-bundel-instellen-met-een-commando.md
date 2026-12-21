# DEC-24 De bundel instellen met een commando

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `node declaraties/bundel.mjs` op de pc worden de stand getoond, de bundel aan of uit gezet, de adressen van de twee ontvangers gezet en de grens per dag gewijzigd.
- **Stand in v1:** aan; alleen op de pc, geen scherm en geen route (`declaraties/bundel.mjs:239-257`).
- **Wie:** volgens het commentaar alleen de eigenaar of Claude op zijn woord (`declaraties/bundel.mjs:239`); de code controleert dat niet `[gecontroleerd]`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** het blok onderaan `declaraties/bundel.mjs` (`declaraties/bundel.mjs:240-257`).
- **Regels:**
  - `stand`: toont aan of uit, of de adressen gezet zijn en de grens; niet de adressen zelf (`declaraties/bundel.mjs:254-255`).
  - `adres fleur|vcsw <adres>`: alleen een geldig e-mailadres (`declaraties/bundel.mjs:246-247`).
  - `aan` kan pas als beide adressen gezet zijn (`declaraties/bundel.mjs:249-250`).
  - `grens <cent>`: 1 tot 6 cijfers en hooguit 100000 (`declaraties/bundel.mjs:251-252`).
  - Een waarde wordt samengevoegd met de bestaande instelling (`declaraties/bundel.mjs:244-245`).
  - Bij het lezen wordt een adres alleen gebruikt als het een geldig e-mailadres is en is alleen `true` aan (`declaraties/bundel.mjs:38`).
  - Geen regel in het logboek (`declaraties/bundel.mjs:240-257`).
  - Het adres van `fleur` wordt ook gelezen door de AMEX-mail (module Bank en AMEX, `amex/fleurmail.mjs:17`, `amex/fleurmail.mjs:77`).
- **Gegevens:** leest en schrijft `instelling` (sleutel `declaratie_bundel`).
- **Toets:** `declaraties/toets.mjs:18-19` (adressen gekeurd, grens terug naar 7500, alleen `true` is aan); het commando zelf niet.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Commando | `declaraties/bundel.mjs:239-257` |
| `bundelInstelling` | `declaraties/bundel.mjs:35` |
