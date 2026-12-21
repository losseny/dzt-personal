# MKT-03 Het bord: posts per status

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het beginscherm van Marketing toont de posts in voorbereiding in een kolom per status, met een filter Alles of Van mij en een regel met wat op de gebruiker wacht.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen die in Marketing mag (MKT-01).
- **Schermen:** `/marketing#bord` (`bord`, `marketing/scherm.js:56-72`); een kaart linkt naar `#post/<id>` (`marketing/scherm.js:53-55`).
- **Routes, functie of taak:** `GET /api/marketing` (`marketing/routes.mjs:69-76`). Deze route levert ook de gegevens voor de agenda (MKT-04), de resultaten (MKT-13) en de post (MKT-06).
- **Regels:** hooguit 500 posts, op `gepland_op` met lege datums achteraan en daarna het nieuwste id eerst; `afgekapt` is waar bij 500 (`marketing/routes.mjs:72`, `marketing/routes.mjs:74`) en het scherm meldt dat dan (`marketing/scherm.js:71`). Het antwoord bevat ook de pilaren, de mensen die auteur kunnen zijn, `ik` (id, eigenaar, extern) en de lijsten van statussen, segmenten en visuals (`marketing/routes.mjs:71-75`). Gepubliceerde posts staan niet op het bord (`marketing/scherm.js:66`). Van mij filtert op `auteur_id` (`marketing/scherm.js:58`). De wachtregel telt voor de eigenaar de posts in de reviewstatus van de eigenaar en voor een schrijver de eigen posts in `aanpassen` (`marketing/scherm.js:59-62`). Het scherm haalt de gegevens hooguit eens per 30.000 ms opnieuw op, behalve bij Ververs (`marketing/scherm.js:280-284`).
- **Gegevens:** leest `marketing_post`, `marketing_beeld` (alleen de ids), `marketing_pilaar`, `gebruiker`, `marketing_lid`.
- **Toets:** `marketing/toets.mjs:109` (een post maken en lezen); het scherm zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/marketing'`, `KOLOMMEN`, `MENSEN` | `marketing/routes.mjs:69`, `marketing/routes.mjs:20`, `marketing/routes.mjs:43` |
| `bord`, `kaart`, `toon`, `laad` | `marketing/scherm.js:56`, `marketing/scherm.js:53`, `marketing/scherm.js:281`, `marketing/scherm.js:49` |
