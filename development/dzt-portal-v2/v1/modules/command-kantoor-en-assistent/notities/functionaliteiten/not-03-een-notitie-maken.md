# NOT-03 Een notitie maken

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker maakt een nieuwe notitie met titel, tekst, eventueel project of klant, gedeeld of privé. Het toestel bedenkt de `uuid`; wie dezelfde `uuid` nog eens stuurt, krijgt dezelfde notitie terug.
- **Stand in v1:** aan; geen vlag in de route (`notities.mjs:265-282`).
- **Wie:** `notitie.schrijven` (`notities.mjs:266`).
- **Schermen:** Command `#notitie/nieuw`, `#notitie/nieuw~<project>` en `#notitie/nieuwk~<klant>` (`app.js:2125-2126`); portaal dezelfde paden (`portaal/portaal.js:2239-2242`, `portaal/portaal.js:2793`); de knop + in de lijst (`app.js:2053`); het venster op de klantkaart (`app.js:513`). Het scherm stuurt de eerste keer `POST` en vervangt daarna het adres door het echte id (`app.js:2178-2181`).
- **Routes, functie of taak:** `POST /api/notities` (`notities.mjs:265-282`).
- **Regels:** `uuid` is verplicht en moet de vorm van een uuid hebben (`notities.mjs:267`, `notities.mjs:41`). Titel 1 tot 200 tekens, tekst hooguit 100.000 tekens, `project_id` en `klant_id` een id of leeg, `prive` ja of nee (`velden`, `notities.mjs:49-56`). Zonder `project_id` in het verzoek zoekt de server het project in de tekst (`notities.mjs:271-272`, zie [NOT-04](not-04-project-uit-de-tekst-herkennen.md)). Bestaat de `uuid` al: dezelfde maker krijgt het bestaande id met `bestond: true`, een ander 409 (`notities.mjs:273-279`). `prive` is standaard `false` (`notities.mjs:274`). Audit `notitie.aangemaakt` met `project_id`, `herkend` en `prive` (`notities.mjs:280`). De server leest hooguit 400.000 bytes als body (`server.mjs:1621`).
- **Gegevens:** schrijft `notitie`; `audit_event`.
- **Toets:** `toets.mjs:2290`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notities'`, `velden`, `UUID` | `notities.mjs:265`, `notities.mjs:49`, `notities.mjs:41` |
| `bewaar` in `toonNotitie` | `app.js:2171` |
