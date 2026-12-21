# NOT-15 Voorbereiden: notities en vragen per klant

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vlak voor een meeting met een klant ziet de gebruiker de notities van die klant en zijn projecten met hun open en beantwoorde vragen, plus achtergrond uit andere modules. Hij vult er antwoorden in of begint een nieuwe notitie bij de klant.
- **Stand in v1:** aan (`notities.mjs:255-263`).
- **Wie:** `notitie.schrijven` (`notities.mjs:256`); alleen notities die hij mag zien (`notities.mjs:260`).
- **Schermen:** Command `#voorbereiden/<klant>` (`toonVoorbereiden`, `app.js:2498-2524`; achtergrond uit `/api/klantbriefing/:id` en `/api/klanten/:id`, `app.js:2500-2508`); portaal `/#voorbereiden/<klant>` (`voorbereidenScherm`, `portaal/portaal.js:2412-2422`, `portaal/portaal.js:2794`). Het blok Notities op de klantkaart gebruikt dezelfde route (zie [NOT-16](not-16-notities-op-de-klantkaart-en-het-notitievenster.md)).
- **Routes, functie of taak:** `GET /api/voorbereiden/:id` (`notities.mjs:255-263`).
- **Regels:** een onbekende klant geeft 404 (`notities.mjs:257-258`). Notities met `klant_id` gelijk aan de klant of met een project van die klant, niet verwijderd, de nieuwste 30, met de eerste 400 tekens (`notities.mjs:259-260`). Per notitie de vragen zonder `weg_op` (`notities.mjs:261-262`). Het scherm telt de open vragen (`app.js:2509`). Offline klaarzetten zie [NOT-11](not-11-synchronisatie-en-offline-kopie-in-command.md).
- **Gegevens:** leest `klant`, `notitie`, `project`, `notitie_vraag`.
- **Toets:** `toets.mjs:2366` (kop: "Voorbereiden").
- **Zekerheid:** `[gecontroleerd]`. De achtergrond hoort bij andere modules (zie [koppelingen](../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/voorbereiden/:id'` | `notities.mjs:255` |
| `toonVoorbereiden`, `voorbereidenScherm` | `app.js:2498`, `portaal/portaal.js:2412` |
