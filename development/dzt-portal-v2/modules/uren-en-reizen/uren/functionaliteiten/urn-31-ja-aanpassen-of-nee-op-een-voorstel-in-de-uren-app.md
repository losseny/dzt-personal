# URN-31 Ja, Aanpassen of Nee op een voorstel in de Uren-app

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk voorstel van de week staat bij Te bevestigen en op de tijdlijn; Ja schrijft het stuk in één tik, Aanpassen opent het formulier, Nee veegt het weg. Bij een afspraak op een plek rekent het scherm de reis ervoor en erna.
- **Stand in v1:** aan voor Ja, Aanpassen en Nee (geen flag, zie URN-28 en URN-23). De reis rond een afspraak staat achter de flag `uren.reisrij`, beginwaarde false (`migraties/1185-reisrij.sql:27`, `urenapp/routes.mjs:50`, `urenapp/urenapp.js:337`, `urenapp/urenapp.js:729`). `[gecontroleerd]`.
- **Wie:** `uur.eigen`; de reis rond een afspraak alleen met de reisrij aan en `rit.eigen` (`urenapp/urenapp.js:337`).
- **Schermen:** Uren-app (`voorstelRij` op `urenapp/urenapp.js:364-400`, `voorstelVenster` op `urenapp/urenapp.js:440-442`, Te bevestigen op `urenapp/urenapp.js:527-534`).
- **Routes, functie of taak:** `POST /api/urenstuk` met `voorstel` (URN-28), `POST /api/urenvoorstel` met `nee` (URN-23), `GET /api/ritafstand` (module Ritten).
- **Regels:** Ja is uit zonder projectvoorstel (`urenapp/urenapp.js:371`). Bij een fysieke afspraak wordt het stuk een klantstuk met de eerste regel van de plek als bestemming en de km van een eerdere rit of van de route (`urenapp/urenapp.js:367-374`). De reis rond de afspraak (`reisVan`, `urenapp/urenapp.js:345-362`): alleen als het project een taak `travel hours` heeft en de afspraak zelf geen reisuur is; de reistijd is de eigen laatste tijd naar die plek of anders de route (`urenapp/logica.js:265-273`), verdeeld over heen en terug (`urenapp/logica.js:208-212`); geen km en geen reisuur als er die dag al naar die plek is gereisd; geen reisuur als er die dag al een los reisuur staat (`urenapp/urenapp.js:352-361`).
- **Gegevens:** via de genoemde routes.
- **Toets:** `urenapp/toets.mjs:297`, `urenapp/toets.mjs:849`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstelRij`, `reisVan`, `UrenLogica.reisRond` | `urenapp/urenapp.js:364`, `urenapp/urenapp.js:345`, `urenapp/logica.js:208` |
