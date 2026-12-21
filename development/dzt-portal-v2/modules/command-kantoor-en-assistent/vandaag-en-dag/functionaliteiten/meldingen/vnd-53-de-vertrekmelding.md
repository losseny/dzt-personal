# VND-53 De vertrekmelding

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een melding wanneer de eigenaar moet vertrekken naar de eerste afspraak met een plek, met live verkeer, wat mee moet en knoppen Navigeer en Toon QR of Open. Met de schaduwstand wordt alleen gemeten en vastgelegd.
- **Stand in v1:** schaduw: `cc.push.vertrek` begint `false`, `cc.push.vertrek-meten` begint `true` (`migraties/513-push-vertrek.sql:23-26`); in de schaduw wordt gemeten en `schaduw` vastgelegd, nooit gestuurd (`meldingen/bundel.mjs:120-122`, `meldingen/bundel.mjs:157`).
- **Wie:** de toestellen van de eigenaar.
- **Schermen:** de pushmelding; een tik opent het startscherm (`meldingen/bundel.mjs:162-165`).
- **Routes, functie of taak:** stap 0 van elke bundelronde (`meldingen/bundel.mjs:179-181`); `vertrekStap` (`meldingen/bundel.mjs:125`); `vertrek.doel` en `vertrek.meet` (`dag/routes.mjs:382-422`); `vertrekTekst`, `vertrekTijd`, `druk`, `VERTREK` (`dag/kern.mjs:183`, `dag/kern.mjs:273-281`). De stand zet de eigenaar op de server met `npm run meldingen -- vertrek aan|schaduw|uit` (`scripts/meldingen.mjs:9`, `scripts/meldingen.mjs:20`, `scripts/meldingen.mjs:27`); de functie `overstap` (`scripts/meldingen.mjs:53-61`); de stand lezen: VND-59.
- **Regels:**
  - Het script zet twee sleutels: `aan` zet `cc.push.vertrek` aan en `cc.push.vertrek-meten` aan; `schaduw` zet `cc.push.vertrek` uit en `cc.push.vertrek-meten` aan; `uit` zet beide uit (`scripts/meldingen.mjs:18`, `scripts/meldingen.mjs:58-59`).
  - `vertrek aan` weigert zonder actief toestel (een rij in `push_toestel` zonder `verlopen`): er verandert niets en het script eindigt met code 1 (`scripts/meldingen.mjs:54-57`).
  - Volgens het commentaar staat het oude CC sinds 18 november 2026 uit en is het op 20 november 2026 gearchiveerd, zodat er geen tweede afzender meer eerst uit hoeft (`scripts/meldingen.mjs:50-51`); het script raakt het oude CC niet `[gecontroleerd]`.
  - Beide flags uit: niets, ook geen Routes-vraag (`meldingen/bundel.mjs:126`).
  - Eerste meting vanaf drie uur vóór het begin, of een half uur vóór een vroeger reisblok; geen tweede poging bij `geen_route` (`meldingen/bundel.mjs:128-137`).
  - Live meting één keer, 20 minuten plus reistijd plus marge vóór het begin; druk = minstens 10 minuten eerder weg (`meldingen/bundel.mjs:141-149`, `dag/kern.mjs:183`).
  - Melding bij druk meteen, anders 15 minuten vóór het vertrek (`meldingen/bundel.mjs:150-151`).
  - Stil buiten 06:00-22:00; de rust telt niet (`meldingen/bundel.mjs:121-122`, `meldingen/bundel.mjs:154-158`).
  - Bij een privé-afspraak geen Navigeer en geen Neem mee (`dag/routes.mjs:400-402`, `meldingen/bundel.mjs:162`).
  - Ging de vertrekmelding uit, dan schuift de rest één ronde op (`meldingen/bundel.mjs:179-181`).
  - Het kantoor telt als bestemming als het bedrijfsadres niet het vertrekadres is (`dag/routes.mjs:391-392`).
  - Een rij per afspraak en begintijd; alleen ids, tijden en minuten (`migraties/513-push-vertrek.sql:5-7`).
- **Gegevens:** `push_vertrek` (`migraties/513-push-vertrek.sql:8-22`), `push_toestel`, `instelling`.
- **Toets:** `meldingen/toets.mjs` `[onbekend]` welk blok de vertrekmelding dekt.
- **Zekerheid:** `[gecontroleerd]`; de stand van de flags in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vertrekStap` | `meldingen/bundel.mjs:113-168` |
| `vertrek.doel`, `vertrek.meet` | `dag/routes.mjs:382-422` |
| `overstap` (script) | `scripts/meldingen.mjs:49-61` |
