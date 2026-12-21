# NOT-20 Zelf iets in het dossier zetten vanuit een notitie

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een notitie zet de eigenaar zelf een todo, open vraag, afspraak, opmerking of mail te sturen in het dossier, zonder model. Een todo en een mail staan meteen op Ja.
- **Stand in v1:** aan (`notities.mjs:202-221`).
- **Wie:** alleen de eigenaar met `notitie.schrijven` (`notities.mjs:203-204`); de notitie moet zichtbaar zijn (`notities.mjs:205`).
- **Schermen:** Command, de invoerregel in de kaart "Uit deze notitie" (`app.js:2401-2423`; de kaart alleen voor de eigenaar en niet bij privé, `app.js:2274`); portaal, "In het klantdossier" met "Zet erbij" (`dossierBlok`, `portaal/portaal.js:2361-2401`). De balk boven de notitie zegt waar het heen gaat (`notitieDossierBalk`, `app.js:2334-2344`).
- **Routes, functie of taak:** `POST /api/notities/:id/dossier` (`notities.mjs:202-221`).
- **Regels:** `soort` is `vraag`, `stap`, `afspraak`, `opmerking` of `mail`; tekst 3 tot 500 tekens; `wie` hooguit 120 tekens; `deadline` als JJJJ-MM-DD (`notities.mjs:206-209`). De klant is die van de notitie, anders die van het project, anders geen; zonder klant hoort de regel bij de notitie (`notities.mjs:210-211`). Beginstand: `stap` en `mail` op `ja`, de rest op `open` (`notities.mjs:212`). De sleutel is klant of notitie, soort en de tekst in kleine letters met enkele spaties; dezelfde tekst nog eens geeft de bestaande regel, die alleen vanuit `nee`, `voorstel` of `later` de nieuwe stand krijgt en bron `zelf` (`notities.mjs:213-217`). Daarna `notion_rv = NULL` op de notitie (`notities.mjs:218`). Audit `dossier.zelf` (`notities.mjs:219`). Offline gaat het verzoek in de wachtrij (`app.js:5098`).
- **Gegevens:** leest `project`; schrijft `dossier_item`, `notitie`; `audit_event`.
- **Toets:** `toets.mjs:2388` (kop: "Zelf invullen").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notities/:id/dossier'` | `notities.mjs:202` |
| `invoer` in `klantDossierKaart`, `dossierBlok`, `notitieDossierBalk` | `app.js:2401`, `portaal/portaal.js:2361`, `app.js:2334` |
