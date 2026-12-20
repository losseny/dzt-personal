# HOM-53 Een notitie schrijven en bijwerken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een notitie met titel, tekst, klant, project en een vinkje alleen voor mij. De notitie bewaart vanzelf. Erbij: een foto laten lezen, weghalen, een eerdere versie terugzetten, een ingesproken notitie vrijgeven of wissen, vragen beantwoorden, het klantdossier vullen en todo's uit de notitie aannemen.
- **Stand in v1:** aan (`portaal/portaal.js:2237-2410`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2793`).
- **Schermen:** `/#notitie/<id>`, `/#notitie/nieuw`, `/#notitie/nieuw~<project>`, `/#notitie/nieuwk~<klant>`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/notities/:id`, `POST /api/notities`, `PUT /api/notities/:id`, `DELETE /api/notities/:id`, `POST /api/notities/:id/terug`, `POST /api/notities/:id/stem`, `POST /api/notities/:id/vragen`, `POST /api/notities/:id/dossier`, `POST /api/notities/:id/todo`, `POST /api/dossier/:id`, `POST /api/notitiefoto`, `GET /api/werkprojecten`, `GET /api/werkklanten` (`portaal/portaal.js:2241`, `portaal/portaal.js:2267-2268`, `portaal/portaal.js:2301`, `portaal/portaal.js:2307`, `portaal/portaal.js:2324`, `portaal/portaal.js:2332`, `portaal/portaal.js:2347`, `portaal/portaal.js:2365`, `portaal/portaal.js:2378`, `portaal/portaal.js:2405`).
- **Regels:** Bewaren gebeurt 1500 ms na de laatste wijziging, bij het verlaten van de hash en als het tabblad verborgen wordt (`portaal/portaal.js:2281-2289`). Er staat geen kladversie op het toestel; lukt bewaren niet, dan blijft de tekst in beeld met een melding (`portaal/portaal.js:2213`, `portaal/portaal.js:2276`). Een nieuwe notitie krijgt een `uuid` van het scherm (`portaal/portaal.js:2242`, `portaal/portaal.js:2267`). Wijzigen stuurt de `row_version` mee; bij een 409 stopt het bewaren en kiest de gebruiker tussen bewaren als nieuwe notitie of de andere versie laden (`portaal/portaal.js:2268-2275`). Kiest de gebruiker zelf geen project, dan gaat `project_id` niet mee en laat het scherm zien welk project de server herkende (`portaal/portaal.js:2257-2258`). Een foto wordt verkleind tot hooguit 2000 pixels en de gelezen tekst komt onderaan met de kop dat hij nagekeken moet worden (`portaal/portaal.js:2298-2302`). Het blok voor het klantdossier staat er niet bij een privénotitie (`portaal/portaal.js:2315`). Een antwoord op een vraag bewaart bij het verlaten van het veld (`portaal/portaal.js:2345-2348`).
- **Gegevens:** Leest en schrijft via de modules Notities, Dossier en Stemnotitie.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`; de regels 2237-2410 zijn gelezen tot 210 tekens per regel. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieScherm`, `bewaar`, `velden` | `portaal/portaal.js:2237`, `portaal/portaal.js:2260`, `portaal/portaal.js:2254` |
| `stemBlok`, `vragenBlok`, `dossierBlok`, `todoBlok` | `portaal/portaal.js:2329`, `portaal/portaal.js:2341`, `portaal/portaal.js:2361`, `portaal/portaal.js:2403` |
