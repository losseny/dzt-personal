# KNS-31 De reis van lead tot klant

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** acht stappen van lead tot klant (Lead, Goedgekeurd, Benaderd, Reactie, Gesprek, Deal, Offerte, Klant) met per stap het aantal in de laatste 90 dagen, de doorstroom ten opzichte van de vorige bekende stap en hoeveel er nu in die stap staan, elk met een bron.
- **Stand in v1:** achter de flag `salesapp` (beginwaarde false, `migraties/1030-salesapp.sql:6-8`; `acquisitie/routes.mjs:27`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar), nooit het agent-account; anders 404 (`acquisitie/routes.mjs:27`). Het scherm toont dan "Acquisitie is alleen voor de eigenaar." (`salesapp/salesapp.js:396`).
- **Schermen:** DZT Sales › Acquisitie, kaart Van lead tot klant (`salesapp/salesapp.js:399-410`, `salesapp/salesapp.js:477-482`).
- **Routes, functie of taak:** `GET /api/acquisitie` (`acquisitie/routes.mjs:33-56`), het deel `reis`; `reis` (`acquisitie/kern.mjs:80-99`).
- **Regels:** de periode is `PERIODE_DAGEN` = 90 (`acquisitie/kern.mjs:6`, `acquisitie/routes.mjs:36`). Tellingen uit `kantoor_lead` (voorgesteld zonder de uitgesloten, akkoord, verstuurd, geaccepteerd, gesprek) en `offerte_versie` (uitgegeven, akkoord) (`acquisitie/routes.mjs:38-45`). "Nu" per stap uit `kantoor_lead`; Gesprek alleen in de laatste 60 dagen (`acquisitie/routes.mjs:46-48`). Deal heeft geen telling over de periode, alleen de stand van nu uit de kansen (`acquisitie/kern.mjs:89`). De doorstroom is een verhouding tussen opeenvolgende bekende stappen, geen cohort (`acquisitie/kern.mjs:93-98`). Lukt het lezen van de kansen niet, dan is Deal "niet gelezen" (`acquisitie/routes.mjs:53-54`).
- **Gegevens:** leest `kantoor_lead`, `offerte_versie`; de kansen via `pipeline()` (KNS-30).
- **Toets:** `acquisitie/toets.mjs:34`.
- **Zekerheid:** `[gecontroleerd]`. De bronteksten noemen nog "Notion Pipeline" terwijl de kansen uit de database komen (`acquisitie/kern.mjs:81`, `acquisitie/kern.mjs:89`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reis`, `PERIODE_DAGEN` | `acquisitie/kern.mjs:80`, `acquisitie/kern.mjs:6` |
| `'GET /api/acquisitie'`, `reisKaart` | `acquisitie/routes.mjs:33`, `salesapp/salesapp.js:399` |
