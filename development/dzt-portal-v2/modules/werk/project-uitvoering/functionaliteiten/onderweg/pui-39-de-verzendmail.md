# PUI-39 De verzendmail op Onderweg

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een verzendmail van een bekende leverancier of een vervoerder komt op Onderweg: bij de inkoopregel als die zeker is, anders als los pakket, met vervoerder en verwachte datum.
- **Stand in v1:** achter het beleid `ontvangst.verzendmail`, beginstand `schaduw` (`migraties/1260-ontvangst.sql:32`). In de schaduw krijgt de rij stand `schaduw`; bij de inkoopregel zijn vervoerder en datum dan al zichtbaar, een los pakket niet (`ontvangst/ontvangst.mjs:98`, `ontvangst/ontvangst.mjs:139`, `ontvangst/ontvangst.mjs:143`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de mailacties roepen het aan (`mail/acties.mjs:343-349`).
- **Schermen:** de regel op `/onderweg` (Van, met, verwacht) of Nog geen verzendmail gezien (`ontvangst/scherm.js:52-53`).
- **Routes, functie of taak:** `bijVerzendmail` (`ontvangst/ontvangst.mjs:82-108`), met `isVerzending`, `vervoerderVan`, `verwachtUit`, `leverancierIn` (`ontvangst/ontvangst.mjs:33-75`).
- **Regels:**
  - Een gesprek dat als privé of spam gewogen is of privé lijkt, telt nooit (`ontvangst/ontvangst.mjs:83`, `mail/acties.mjs:347`).
  - Het moet op een verzending lijken (vaste woorden in onderwerp of tekst) (`ontvangst/ontvangst.mjs:42-43`, `ontvangst/ontvangst.mjs:84`).
  - Alleen van een bekende leverancier (op het domein van het adres, of de naam in de tekst), of met precies één `[OF-…]` van een lopend project in het onderwerp; anders `onbekende_afzender` (`ontvangst/ontvangst.mjs:69-75`, `ontvangst/ontvangst.mjs:85-89`).
  - Zeker bij een regel: via `[OF-…]` het project; daarin precies één open regel van die leverancier, of de enige open regel (`ontvangst/ontvangst.mjs:90-96`).
  - Vervoerder uit een vaste lijst van zeven namen op domein of tekst (`ontvangst/ontvangst.mjs:25`, `ontvangst/ontvangst.mjs:33-39`).
  - De verwachte datum alleen als hij letterlijk in een zin met verwacht, bezorg, lever, deliver of arriv staat, vanaf vandaag tot 60 dagen later (`ontvangst/ontvangst.mjs:45-66`).
  - Heeft de regel al een rij, dan alleen vervoerder, datum en leverancier aanvullen zolang hij niet binnen is (`ontvangst/ontvangst.mjs:99-104`). Eén rij per gesprek (`migraties/1260-ontvangst.sql:9`, `ontvangst/ontvangst.mjs:105-107`).
  - Alleen het onderwerp wordt bewaard als titel, hooguit 300 tekens (`ontvangst/ontvangst.mjs:97`).
  - Geeft een code terug, die de mailacties tellen (`ontvangst/ontvangst.mjs:107`, `mail/acties.mjs:349`).
- **Gegevens:** schrijft `ontvangst`; leest `offerte`, `project`, `projectstap`; de lijst `LEVERANCIERS` uit `kantoor/leveranciers.mjs`.
- **Toets:** `ontvangst/toets.mjs:9-32` (puur), `ontvangst/toets.mjs:79`.
- **Zekerheid:** `[gecontroleerd]`; `kantoor/leveranciers.mjs` en `orders/inkoopstatus.mjs` (`kaal`, `pastOp`, `leverancierNamen`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bijVerzendmail`, `isVerzending`, `vervoerderVan`, `verwachtUit`, `leverancierIn` | `ontvangst/ontvangst.mjs:82`, `ontvangst/ontvangst.mjs:42`, `ontvangst/ontvangst.mjs:33`, `ontvangst/ontvangst.mjs:49`, `ontvangst/ontvangst.mjs:69` |
| de aanroep in de mailacties | `mail/acties.mjs:345` |
