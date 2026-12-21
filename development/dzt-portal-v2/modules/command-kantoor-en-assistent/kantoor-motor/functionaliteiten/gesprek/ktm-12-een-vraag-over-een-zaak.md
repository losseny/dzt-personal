# KTM-12 Een vraag over één zaak

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vanuit een mailgesprek (de werklijst, het werkitem, een kaart) vraagt de eigenaar iets over die ene zaak. De server zet dat gesprek vooraan in de context en kiest wie antwoordt. Andere schermen lezen per zaak terug wat het Kantoor erover zei.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** Praat met op een kaart in het Kantoor (`app.js:10397`, "Over:" `app.js:10558-10559`); de werklijst en het werkitem in Command (`app.js:5839`, `app.js:6005`, `app.js:6174`, `app.js:7910`, `app.js:8052`; module Mail en communicatie of Vandaag en dag).
- **Routes, functie of taak:** `POST /api/kantoor {tekst, over: 'vraag:<uuid>'}` (`kantoor/routes.mjs:618-623`); `GET /api/kantoor?over=vraag:<uuid>` (`kantoor/routes.mjs:424-431`); `GET /api/kantoor?zaken=<uuid,...>` (`kantoor/routes.mjs:435-451`); `zaakItem` (`kantoor/bronnen.mjs:388-397`).
- **Regels:** een zaak die privé is of waarvan de nieuwste versie nog niet gewogen is, geeft 404 (`kantoor/bronnen.mjs:393`, `kantoor/routes.mjs:621`). Zonder gekozen medewerker de secretaris, tenzij de tekst precies één medewerker noemt (`kantoor/routes.mjs:622`). De zaak staat altijd vooraan in de context (`kantoor/routes.mjs:675-683`) en de prompt zegt het model dat "dit" over die zaak gaat (`kantoor/motor.mjs:296-297`). `?over` geeft hooguit 20 berichten en hoeveel op ja wachten (`kantoor/routes.mjs:427-430`). `?zaken` neemt hooguit 100 ids, kijkt 14 dagen terug en geeft per zaak het nieuwste voorstel dat op ja wacht, het laatste chatbericht (hooguit 600 tekens) en de stand van een onderzoek (`kantoor/routes.mjs:436-450`).
- **Gegevens:** leest `mail_threads`, `mail_weging`, `mail_messages`, `kantoor_bericht`, `mail_drafts`; schrijft zoals KTM-10.
- **Toets:** `kantoor/toets.mjs:1301`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `over` in de POST, tak `?over`, tak `?zaken`, `zaakItem`, `wachtOpJa` | `kantoor/routes.mjs:618`, `kantoor/routes.mjs:424`, `kantoor/routes.mjs:435`, `kantoor/bronnen.mjs:388`, `kantoor/routes.mjs:127` |
