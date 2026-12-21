# VND-52 Urgent tussendoor

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** tussen de bundels door één melding als er op Open iets nieuw urgent is (Nu, rang 0, niet privé). Een tik opent die zaak.
- **Stand in v1:** achter de flag `cc.push.urgent` (beginwaarde zoals de bundels, `migraties/511-bundels.sql:26`).
- **Wie:** de toestellen van de eigenaar.
- **Schermen:** de pushmelding; de tik opent het gesprek in Command, een eigen link van Service, of Open (`meldingen/bundel.mjs:90-97`).
- **Routes, functie of taak:** in `bundelKern` (`meldingen/bundel.mjs:237-280`); `urgentVan` (`meldingen/bundel.mjs:50`), `urgentTekst` (`meldingen/bundel.mjs:83`), `urgentLink` (`meldingen/bundel.mjs:92`). De schakelaar zet de eigenaar op de server met `npm run meldingen -- aan|uit urgent` (`scripts/meldingen.mjs:7`, `scripts/meldingen.mjs:16-17`, `scripts/meldingen.mjs:29`); het aantal urgente meldingen van vandaag toont `npm run meldingen -- stand` (VND-59, `scripts/meldingen.mjs:40-41`).
- **Regels:**
  - Per zaak en versie één keer; een nieuw bericht in het gesprek is nieuw (`meldingen/bundel.mjs:49-51`).
  - Eén melding per ronde, hooguit `URGENT_PER_DAG` = 5 per dag (`meldingen/bundel.mjs:29`, `meldingen/bundel.mjs:265-267`).
  - Geen inhaalgolf: wat bekend werd toen er niet gestuurd kon worden (geen toestel, gepauzeerd, de eerste ronde) staat op `gezien` (`meldingen/bundel.mjs:247-253`).
  - Stille uren of rust: `nacht`; dat neemt de ochtendbundel mee of het gaat één keer los (`meldingen/bundel.mjs:239-244`, `meldingen/bundel.mjs:255`).
  - In de gym, bij een privé-afspraak, onderweg, in een meeting en in een training alleen wat echt urgent is; de rest wacht (`meldingen/bundel.mjs:256-263`).
  - Een reis zonder titel; hooguit 120 tekens (`meldingen/bundel.mjs:83-88`).
  - Opruimen na 60 dagen (`meldingen/bundel.mjs:278-279`).
- **Gegevens:** `push_urgent` (`migraties/511-bundels.sql:11-17`, `migraties/512-bundels-nacht.sql:4-5`), `push_toestel`.
- **Toets:** `meldingen/toets.mjs:134`, `meldingen/toets.mjs:185`, `meldingen/toets.mjs:196`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `urgentVan`, `urgentTekst`, `urgentLink`, `URGENT_PER_DAG` | `meldingen/bundel.mjs:29-97` |
| Urgent in `bundelKern` | `meldingen/bundel.mjs:237-280` |
| De schakelaar zetten (script) | `scripts/meldingen.mjs:16-31` |
