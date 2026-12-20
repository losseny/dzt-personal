# SCH-26 Vraag DZT in het zoekvenster

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het zoekvenster staat een knop Vraag DZT. Hij toont eerst kaarten, vaste regels (ook als beslisboom) en artikelen uit de kennisbank; pas op een tweede tik komt het antwoord van de assistent. De gebruiker kan een duim geven.
- **Stand in v1:** aan voor wie `vraagdzt` waar heeft in `/api/ik` (`dzt-schil.js:717`, `dzt-schil.js:1143`), alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). Welke vlag daarachter zit hoort bij de module van Vraag DZT. `[gecontroleerd]`.
- **Wie:** wie het zoekvenster heeft en `vraagdzt` in `/api/ik`. Een regel in de schaduw aanzetten: wie de server zo'n regel teruggeeft (`dzt-schil.js:1174-1177`).
- **Schermen:** het zoekvenster (SCH-25).
- **Routes, functie of taak:** `POST /api/vraagdzt` (`dzt-schil.js:1170`), `POST /api/vraagdzt/<id>/ai` (`dzt-schil.js:1187`), `POST /api/vraagdztduim` (`dzt-schil.js:1154`), `POST /api/vraagdztregel` (`dzt-schil.js:1176`); alle vier horen bij de module van Vraag DZT (map `vraagdzt/`). `vraag` (`dzt-schil.js:1166-1195`), `speler` (`dzt-schil.js:1158-1165`), `duim` (`dzt-schil.js:1151-1156`).
- **Regels:** de knop staat er bij minstens twee tekens (`dzt-schil.js:1143`). Een tekst telt als vraag bij een vraagteken aan het eind of vier woorden of meer; dan staat de knop bovenaan de treffers, anders onderaan (`dzt-schil.js:1142`, `dzt-schil.js:1216`). Zonder treffers stelt Enter in het veld de vraag (`dzt-schil.js:1250`). Elk verzoek draagt een `idempotency-key` (`dzt-schil.js:1137`). Een regel die niet aan staat krijgt het label schaduw en een knop om hem aan te zetten voor het team (`dzt-schil.js:1176-1178`). De bronnen van de assistent linken naar `/learning#kennis/<id>` (`dzt-schil.js:1189`). De duim staat er bij kaarten of regels en bij een antwoord met `kennis_vraag` (`dzt-schil.js:1189`, `dzt-schil.js:1192`).
- **Gegevens:** geen eigen gegevens.
- **Toets:** geen toets gevonden voor het scherm; `vraagdzt/toets.mjs` is niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de routes zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraag`, `vraagKnop`, `isVraag` | `dzt-schil.js:1166`, `dzt-schil.js:1143`, `dzt-schil.js:1142` |
| `speler`, `duim` | `dzt-schil.js:1158`, `dzt-schil.js:1151` |
