# PRF-24 Bronnen en de kantoorwifi per collega beheren (script)

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script op de server maakt een sleutel voor een bron, trekt hem in, zet de kantoorwifi voor één collega aan of uit en toont de stand.
- **Stand in v1:** aan als script (`package.json:105`, `wieiswaar/beheer.mjs:1-31`). `[gecontroleerd]`.
- **Wie:** wie op de server `npm run wieiswaar` kan draaien; het script opent de database met de rol `eigenaar` (`wieiswaar/beheer.mjs:12`). Het commentaar zegt dat de kantoorwifi pas aan gaat nadat de collega is ingelicht (`wieiswaar/beheer.mjs:5`).
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run wieiswaar -- stand | sleutel nieuw <label> | sleutel intrekken <id> | wifi <account> aan|uit` (`wieiswaar/beheer.mjs:2-5`, `wieiswaar/beheer.mjs:11`).
- **Regels:** Een nieuwe sleutel is 32 willekeurige bytes; alleen de hash wordt bewaard en de sleutel wordt één keer getoond (`wieiswaar/beheer.mjs:15-17`). Het label wordt op 60 tekens afgekapt (`wieiswaar/beheer.mjs:16`). Intrekken zet `actief` op onwaar (`wieiswaar/beheer.mjs:19`). `wifi` zoekt het account op id of e-mailadres en zet de vlag `wieiswaar.wifi:<id>` in `feature_flag` (`wieiswaar/beheer.mjs:21-24`); uit wist ook de kantoorstand van die persoon (`wieiswaar/beheer.mjs:25`). Na elke opdracht toont het script de bronnen en voor wie de kantoorwifi aan staat (`wieiswaar/beheer.mjs:27-30`). Het script schrijft geen audit (`wieiswaar/beheer.mjs:13-31`).
- **Gegevens:** schrijft `wieiswaar_bron`, `feature_flag`, `wieiswaar_stand`; leest `gebruiker`.
- **Toets:** geen toets gevonden voor het script zelf; de sleutel en de vlag komen voor in `wieiswaar/toets.mjs:139`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `wieiswaar/beheer.mjs:1` |
| het npm-commando | `package.json:105` |
| tabellen `wieiswaar_stand`, `wieiswaar_bron` | `migraties/1480-wie-is-waar.sql:8`, `migraties/1480-wie-is-waar.sql:14` |
