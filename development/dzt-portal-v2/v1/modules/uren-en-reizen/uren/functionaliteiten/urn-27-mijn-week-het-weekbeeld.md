# URN-27 Mijn week: het weekbeeld

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan de uren van vandaag en de week tegen het doel, een vorm van de laatste vijf werkdagen, de week als strip en als agenda met de dagen als kolommen (geschreven uren en voorstellen op hun tijd), meldingen over lege dagen en een niet ingediende vorige week.
- **Stand in v1:** aan; geen flag voor het scherm (`urenapp/urenapp.js:278-647`). Onderdelen ervan staan achter een flag: de reisrij (`uren.reisrij`, zie URN-34) en de kopie zonder verbinding (`uren.offline`, zie URN-41). `[gecontroleerd]`.
- **Wie:** `uur.eigen` voor schrijven; de week is alleen te bewerken als hij niet ingediend of goedgekeurd is (`urenapp/urenapp.js:312`).
- **Schermen:** Uren-app, scherm Mijn week (`toonWeek`, `urenapp/urenapp.js:278-647`).
- **Routes, functie of taak:** leest `GET /api/uren`, `GET /api/weken`, `GET /api/urenvoorstel?geboekt=1`, `GET /api/urenkopie`, `GET /api/urenbij`, `GET /api/urenreis` en uit andere modules `GET /api/ritten`, `GET /api/mijnvertrekadres`, `GET /api/verlof`, `GET /api/declaraties` (`urenapp/urenapp.js:287-302`).
- **Regels:** een lege dag is een werkdag tot en met vandaag zonder uren, geen feestdag, niet voor de startdatum uit Learning en geen goedgekeurde hele vakantiedag (`urenapp/logica.js:46-48`, `urenapp/urenapp.js:325-327`, `server.mjs:678`). De week heet compleet als hij open is, geen lege dagen heeft, iets bevat en het vrijdag of later is (`urenapp/logica.js:50-53`). Het doel is de norm min het goedgekeurde verlof van die week (`urenapp/urenapp.js:558-559`). Zonder norm rekent het scherm met 2400 minuten per week voor de dagnorm (`urenapp/urenapp.js:582`). Een uur heeft geen eigen tijd: een uur met `van–tot` vooraan in de notitie staat op die tijd, een uur uit de agenda krijgt de tijd van zijn afspraak, de rest staat in de strook zonder tijd (`urenapp/logica.js:103-117`, `urenapp/logica.js:198-203`, `urenapp/urenapp.js:422`). Overlap komt naast elkaar (`urenapp/logica.js:88-95`). De kaart over de vorige week verschijnt als die week `concept` of `teruggestuurd` is en uren bevat (`urenapp/urenapp.js:563-565`). De prikkels van het Seizoen komen uit `UrenLogica.prikkels` (`urenapp/logica.js:73-81`).
- **Gegevens:** via de genoemde routes.
- **Toets:** `urenapp/toets.mjs:219`, `urenapp/toets.mjs:255`, `urenapp/toets.mjs:272`, `urenapp/toets.mjs:280`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonWeek`, `UrenLogica.gaten`, `weekKlaar`, `vorm`, `prikkels`, `tijdlijn`, `uurTijden` | `urenapp/urenapp.js:278`, `urenapp/logica.js:46`, `urenapp/logica.js:50`, `urenapp/logica.js:59`, `urenapp/logica.js:73`, `urenapp/logica.js:88`, `urenapp/logica.js:103` |
