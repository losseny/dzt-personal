# GEH-06 De stand van de koppelingen bekijken

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder ziet per klant en per project of er een koppeling is, hoe die is gemaakt en welke externe titels nog vrij zijn.
- **Stand in v1:** aan.
- **Wie:** `koppeling.beheer` (`koppeling.mjs:128`); het tabblad staat er alleen met dat recht (`app.js:3130`).
- **Schermen:** Command, `#instellingen/koppelingen` (`app.js:3130`, `app.js:3177-3180`, `toonKoppelingen` `app.js:3031-3058`). Het oude adres `#koppelingen` stuurt door naar dit tabblad (`app.js:386-388`). Onder het scherm hangt een kaart van de module notities (`notionKopieKaart`, `app.js:3179`).
- **Routes, functie of taak:** `GET /api/koppelingen` (`koppeling.mjs:127-139`).
- **Regels:** Het antwoord heeft `gelezen_op`, `klanten`, `projecten`, `notion_klanten_vrij` en `notion_projecten_vrij` (`koppeling.mjs:137-138`). De lijsten zijn alle klanten en projecten met `extern_id`, `methode` en de externe titel, eerst de niet-gekoppelde en daarna op naam (`koppeling.mjs:129-132`). Vrij is een rij van `externe_bron` zonder rij in `externe_ref` voor dezelfde bron (`koppeling.mjs:133-135`). `gelezen_op` is het laatste tijdstip over alle rijen van de bron `notion` (`koppeling.mjs:136`). Het scherm toont de tekst over de bron en het tijdstip in de tijdzone Europe/Amsterdam of Nog niet gelezen (`app.js:3054-3055`). Per sectie staat een teller gekoppeld van alle rijen (`app.js:3045`); de tabel toont alleen rijen met `actief` (`app.js:3047`). Een gekoppelde rij toont de externe titel of anders het id en een knop los (`app.js:3048`); een niet-gekoppelde rij een keuzelijst van de vrije titels of een streepje (`app.js:3049-3050`). De kolom Hoe toont automatisch (naam) of de methode (`app.js:3051`).
- **Gegevens:** leest `klant`, `project`, `externe_ref`, `externe_bron`.
- **Toets:** `toets.mjs:358` (rechten), `toets.mjs:1497-1500`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/koppelingen'` | `koppeling.mjs:127` |
| `toonKoppelingen`, `koppelingenTab` | `app.js:3031`, `app.js:3177` |
| de rij in `INSTELLINGEN` | `app.js:3130` |
