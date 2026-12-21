# NOT-16 Notities op de klantkaart en het notitievenster

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klantkaart in Command staan de tien nieuwste notities van de klant. Een gedeelde notitie opent in een venster met titel, project en tekst; Opslaan bewaart hem. Vanaf Voorbereiden en de klantkaart begint de gebruiker een nieuwe notitie bij de klant.
- **Stand in v1:** aan in Command.
- **Wie:** `notitie.schrijven` (`app.js:9157`).
- **Schermen:** klantkaart `#klant/<id>` (`klantNotitiesBlok`, `app.js:2448-2456`, ingevoegd op `app.js:9157`); het venster `notitieVenster` (`app.js:497-520`). Een privé-notitie of een klik met Cmd of Ctrl opent de volledige notitie in plaats van het venster (`app.js:2451`). Meer dan tien notities: een link naar Voorbereiden (`app.js:2454`).
- **Routes, functie of taak:** `GET /api/voorbereiden/:id` voor de lijst (`app.js:2450`); `GET /api/notities/:id`, `POST /api/notities` en `PUT /api/notities/:id` in het venster (`app.js:498`, `app.js:512-513`).
- **Regels:** het venster kiest alleen projecten van die klant (`app.js:499`); bij een nieuwe notitie is de eerste keuze "Herken uit de tekst" (`app.js:502`); `klant_id` is altijd de klant van de kaart (`app.js:509`); een nieuwe notitie is gedeeld (`app.js:513`). Zonder titel en tekst: "Schrijf eerst iets." (`app.js:508`). Na Opslaan: "Notitie bewaard; het dossier verwerkt hem over een paar minuten" (`app.js:514`). Geen herstelkopie (`app.js:495`).
- **Gegevens:** zie [NOT-02](not-02-een-notitie-lezen.md), [NOT-03](not-03-een-notitie-maken.md), [NOT-05](not-05-een-notitie-wijzigen.md).
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`. De klantkaart zelf hoort bij de module Klanten of Command (zie [koppelingen](../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantNotitiesBlok`, `notitieVenster` | `app.js:2448`, `app.js:497` |
