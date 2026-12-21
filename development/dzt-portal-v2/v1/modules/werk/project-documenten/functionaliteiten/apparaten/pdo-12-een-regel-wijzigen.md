# PDO-12 Een regel wijzigen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** velden van een apparaat, document of toegangsregel aanpassen, ook het wachtwoord, de installatie-instructie, de plek, de rol en de eigen groep.
- **Stand in v1:** aan (`werk/projectdoc.mjs:333-349`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:334`, `server.mjs:342`).
- **Schermen:** Werk: het formulier `docBlad` via Bewerk of een tik op een toegangsregel (`werk/scherm.js:3103`, `werk/scherm.js:2611`); Bewaar instructies in het apparaatprofiel (`werk/scherm.js:3082-3088`). Het formulier stuurt alleen wat anders is (`werk/scherm.js:3165-3167`).
- **Routes, functie of taak:** `PUT /api/projectdocrij/:id` (`werk/projectdoc.mjs:333`).
- **Regels:** `row_version` verplicht (400) en gelijk (409) (`werk/projectdoc.mjs:178-180`, `werk/projectdoc.mjs:335`). De velden gaan door `keurRij` (PDO-11). Wachtwoord: een nieuwe waarde versleutelt, een lege tekst laat het staan, `null` haalt het weg (`werk/projectdoc.mjs:332`, `werk/projectdoc.mjs:339-341`). De vorige waarden van wat verandert gaan in `projectdoc_versie`, nooit login of wachtwoord (`werk/projectdoc.mjs:142-145`, `werk/projectdoc.mjs:338`). Wijzigt merk, model of serie van een ingevulde naar een andere ingevulde waarde, dan schrijft de route ook een vervanging (`werk/projectdoc.mjs:97-98`, `werk/projectdoc.mjs:345-346`). Audit `projectdoc.wijzig` met de velden en of het een vervanging was (`werk/projectdoc.mjs:347`). Zonder verbinding kan een wijziging wachten, behalve een login of wachtwoord (`werk/offline.js:31`, `werk/offline.js:287-288`; zie [offline en toestellen](../../offline-en-toestellen.md)).
- **Gegevens:** schrijft `projectdoc`, `projectdoc_versie`, `projectdoc_vervanging`; leest `projectdoc_punt`.
- **Toets:** `werk/toets-projectdoc.mjs:83`, `werk/toets-projectdoc.mjs:91`, `werk/toets-projectdoc.mjs:527`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectdocrij/:id'`, `rij`, `versie`, `isVervanging`, `schrijfVervanging` | `werk/projectdoc.mjs:333`, `werk/projectdoc.mjs:175`, `werk/projectdoc.mjs:142`, `werk/projectdoc.mjs:98`, `werk/projectdoc.mjs:99` |
