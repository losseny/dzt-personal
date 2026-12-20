# HOM-30 De persoonlijke Home: Focus en Overzicht

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een derde vorm van Home met twee standen. Focus toont de eerstvolgende afspraak of de volgende taak; Overzicht toont daarnaast Mijn werk met tabs, de agenda, de uren en ingeklapte blokken voor de dagsamenvatting en voor team en bedrijf.
- **Stand in v1:** achter de flag `home.dagproef.account:<id>`; de sleutel staat in geen migratie, dus zonder rij is hij uit (`server.mjs:670-672`, `scripts/uren.mjs:42-51`). Het scherm kijkt naar `ik.homeDagproef === true` binnen de nieuwe vorm (`portaal/portaal.js:481`, `portaal/portaal.js:496`). `[gecontroleerd]`; de stand in productie is `[onbekend]`.
- **Wie:** Alleen het account van de eigenaar, op zijn eigen id, nooit het agent-account (`server.mjs:672`).
- **Schermen:** Home (`portaal/portaal.js:496-769`); eigen stijl in `portaal/portaal.html:284-288` en verder.
- **Routes, functie of taak:** Geen eigen route; het veld `homeDagproef` in `GET /api/ik` (`server.mjs:672`).
- **Regels:** De pagina begint in Focus (`portaal/portaal.js:761`). Een afspraak telt als dichtbij als hij binnen 15 minuten begint; dan staat hij voorop met een wijzerplaat op de begintijd en schuift de taak naar Daarna (`portaal/portaal.js:685-686`, `portaal/portaal.js:694-720`). De tijd wordt elke 15000 ms opnieuw getekend tot het scherm weg is (`portaal/portaal.js:763-766`). Mijn werk heeft de tabs Overige taken, Besluiten en Onderweg (`portaal/portaal.js:569-576`). Een filter toont alleen regels met de klasse voor escalatie (`portaal/portaal.js:545-552`, `portaal/portaal.js:633-646`). Zoeken filtert de regels die al op het scherm staan (`portaal/portaal.js:578-607`). Afspraken die voorbij zijn zitten achter Eerder vandaag (`portaal/portaal.js:654-662`). Bij een breedte van hooguit 795 pixels of in Focus is de volle agenda ingeklapt als er afspraken zijn (`portaal/portaal.js:756`). De schil verbergt in deze vorm de zijbalk, de tabbalk en een deel van de knoppen in de kop (`portaal/portaal.html:286-288`).
- **Gegevens:** Leest dezelfde routes als Home; `feature_flag` via `GET /api/ik`.
- **Toets:** `toets.mjs:238` (het veld `homeDagproef` alleen voor de eigenaar op zijn eigen id).
- **Zekerheid:** `[gecontroleerd]`; de CSS van deze vorm is niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak `ik.homeDagproef` | `portaal/portaal.js:496` |
| `tekenTijd`, `toonStand`, `dagKnop`, `telWerk` | `portaal/portaal.js:681`, `portaal/portaal.js:752`, `portaal/portaal.js:669`, `portaal/portaal.js:633` |
| `homeWijzer`, `homePictogram` | `portaal/portaal.js:804`, `portaal/portaal.js:826` |
| Het veld in `/api/ik` | `server.mjs:672` |
