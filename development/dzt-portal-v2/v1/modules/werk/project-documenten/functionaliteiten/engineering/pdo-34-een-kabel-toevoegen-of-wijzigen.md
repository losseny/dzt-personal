# PDO-34 Een kabel toevoegen of wijzigen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kabel met nummer, type, lengte, opmerking, twee einden (een apparaat uit de documentatie of een vrij punt) en optioneel patchpaneel, poort en slot toevoegen of wijzigen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:631-641`, `werk/projectdoc.mjs:658-670`). `[gecontroleerd]`.
- **Wie:** alleen `werk.gebruiken`; een partner leest alleen (403) (`werk/projectdoc.mjs:155`, `werk/projectdoc.mjs:633`, `werk/projectdoc.mjs:661`).
- **Schermen:** Werk `#doc/<project>/engineering`, het formulier `kabelBlad` (`werk/scherm.js:2793`); + Kabel in het paneel Bekabeling zet het apparaat bij Naar (`engVanApparaat`, `werk/scherm.js:2865-2871`, `werk/scherm.js:3119`).
- **Routes, functie of taak:** `POST /api/projectdockabels/:id` (id = project) (`werk/projectdoc.mjs:632`), `PUT /api/projectdockabel/:id` (id = kabel) (`werk/projectdoc.mjs:659`); keuring `keurKabel` (`werk/engineering.mjs:194-237`).
- **Regels:** hooguit `MAX_KABELS` (3000) per project (`werk/engineering.mjs:17`, `werk/projectdoc.mjs:636`). Zonder kabelnummer het volgende vrije; met een paneel zonder poort de eerste vrije poort (`werk/projectdoc.mjs:631`, `werk/engineering.mjs:216`, `werk/engineering.mjs:227`). Een kabelnummer is uniek per project (409) (`werk/engineering.mjs:218`). Van en Naar mogen niet hetzelfde punt zijn (`werk/engineering.mjs:215`). Een patchpoort hoort bij een kabel aan een rack; poort 1 tot 96, slot 1 tot 60; een bezette poort geeft 409 (`werk/engineering.mjs:225-234`). Wijzigen met `row_version` (409) (`werk/projectdoc.mjs:665`). Audit `projectdoc.kabel` met de oude en nieuwe stand (`werk/projectdoc.mjs:639`, `werk/projectdoc.mjs:668`). Nieuw met bron `hand` (`werk/projectdoc.mjs:638`). De keuring in `werk/engineering.mjs`, sinds 21 december 2026 deel van deze module (eerder PRJ-56 in Projecten):
  - Kabelnummer: hooguit 30 tekens, in hoofdletters, alleen letters, cijfers, punt, streep en schuine streep (`REF`), anders 400 (`werk/engineering.mjs:68`, `werk/engineering.mjs:216-217`). Het volgende nummer: de letters die het vaakst voorkomen (twee tot acht hoofdletters met twee tot vijf cijfers), het hoogste nummer daarachter plus één, even breed; gaten blijven gaten; zonder zo'n nummer `KAB001` (`werk/engineering.mjs:153-162`).
  - Lengte: een getal in meters zoals "35", "35 m" of "35,5"; ook mm, cm en km; afgerond op 0,1 m; groter dan 0 en kleiner dan 100000; anders 400 (`werk/engineering.mjs:69-83`, `werk/engineering.mjs:219-220`). Geraamd alleen met een lengte (`werk/engineering.mjs:221`).
  - Tekstgrenzen: type 40, opmerking 500, naam, werfnummer, dek en ruimte van een eind 160, patchpaneel 40 tekens (`werk/engineering.mjs:195`, `werk/engineering.mjs:207-209`, `werk/engineering.mjs:221-222`). Een vrij punt moet een naam hebben (`werk/engineering.mjs:208`).
  - Een eind met een apparaat dat in de documentatie van dit project moet staan (400); hangt er al een kabel aan dat apparaat, dan krijgt het eind dezelfde naam, hetzelfde werfnummer, dek en ruimte (`werk/engineering.mjs:199-205`). Een vrij punt dat op het label van precies één apparaat past, gaat naar dat apparaat wijzen (`werk/engineering.mjs:210-211`).
  - Een poort zonder paneel geeft 400 (`werk/engineering.mjs:235`); een vol paneel geeft 400 (`werk/engineering.mjs:228`); een bezette poort mag blijven als de kabel er al zo stond (`werk/engineering.mjs:229-231`); zonder slot het slot van het paneel (`werk/engineering.mjs:232`). De eerste vrije poort telt de poort van de kabel zelf als vrij (`werk/engineering.mjs:186-187`).
- **Gegevens:** schrijft `projectdoc_kabel`, alleen de kolommen in `KABEL_SCHRIJF`: de switchpoort (`poort`), `gepland` en `revisie` nooit, `bron` alleen bij een nieuwe kabel (`werk/engineering.mjs:147-151`, `werk/projectdoc.mjs:156-157`); leest `projectdoc`, `projectdoc_engineering`.
- **Toets:** `werk/toets-projectdoc.mjs:227`, `werk/toets-projectdoc.mjs:247`, `werk/toets-projectdoc.mjs:265`, `werk/toets-projectdoc.mjs:268`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KAB_INS`, `KAB_UPD`, `schrijver`, `keurKabel`, `kabelBlad` | `werk/projectdoc.mjs:156`, `werk/projectdoc.mjs:157`, `werk/projectdoc.mjs:155`, `werk/engineering.mjs:194`, `werk/scherm.js:2793` |
| `volgendNummer`, `lengteUit`, `vrijePoort`, `KABEL_SCHRIJF`, `kabelWaarden` | `werk/engineering.mjs:154`, `werk/engineering.mjs:73`, `werk/engineering.mjs:187`, `werk/engineering.mjs:148`, `werk/engineering.mjs:150` |
