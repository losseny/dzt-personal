# KNS-34 Kennisbank: feiten met bron

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bedrijfsfeiten voor acquisitie (positionering, markt, outreach, taal, partner, doel, kwalificatie, rol, overig) met een sleutel, een tekst en een bron; een feit is voorstel, actief, open besluit of vervallen.
- **Stand in v1:** achter de flag `salesapp` (beginwaarde false, `migraties/1030-salesapp.sql:6-8`; `acquisitie/routes.mjs:27`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar), nooit het agent-account; anders 404 (`acquisitie/routes.mjs:27`). Het scherm toont dan "Acquisitie is alleen voor de eigenaar." (`salesapp/salesapp.js:396`).
- **Schermen:** DZT Sales › Acquisitie, kaart Kennisbank, deel Feiten (`salesapp/salesapp.js:450-468`).
- **Routes, functie of taak:** `GET /api/acquisitie`, het deel `feiten` (`acquisitie/routes.mjs:50`); `POST /api/acquisitie` met `feit` (`acquisitie/routes.mjs:104-118`) of `feitStatus` (`acquisitie/routes.mjs:119-127`); `keurFeit` (`acquisitie/kern.mjs:125-134`).
- **Regels:** sleutel in kleine letters, cijfers, punt en streep, 2 tot 80 tekens; categorie uit de lijst; tekst 3 tot 1000 tekens; bron een https-link of een titel (`acquisitie/kern.mjs:125-134`, `salesapp/salesapp.js:455`). Een bestaande sleutel wordt bijgewerkt; is de tekst of de bron anders, dan gaat het feit terug naar voorstel (`acquisitie/routes.mjs:108-115`). Een feit zonder bron kan niet actief worden (409) (`acquisitie/routes.mjs:122-124`, `migraties/1065-acquisitie.sql:19`). Audit `acquisitie.feit` en `acquisitie.feitstatus` (`acquisitie/routes.mjs:116`, `acquisitie/routes.mjs:125`). Het scherm zegt dat alleen actief wordt gebruikt (`salesapp/salesapp.js:462`); welke code een actief feit gebruikt is niet gevonden `[onbekend]`.
- **Gegevens:** schrijft en leest `acquisitie_feit`; schrijft `audit_event`.
- **Toets:** `acquisitie/toets.mjs:116`.
- **Zekerheid:** `[gecontroleerd]`, behalve het gebruik van actieve feiten `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurFeit`, `CATEGORIEEN`, `FEIT_STATUS` | `acquisitie/kern.mjs:125`, `acquisitie/kern.mjs:11`, `acquisitie/kern.mjs:12` |
| `kennisKaart` | `salesapp/salesapp.js:450` |
