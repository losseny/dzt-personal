# CMD-28 Pushmeldingen tonen en openen

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de servicewerker toont een pushmelding met titel, regel en hooguit twee knoppen, opent bij een tik de juiste pagina en
  vernieuwt de inschrijving als de browser die omwisselt.
- **Stand in v1:** aan waar de werker geregistreerd is.
- **Wie:** wie push heeft aangezet (het aanzetten staat in de mailinstellingen, `pushVak`, `app.js:4285-4317`, module
  achtergrond-en-ai en mail-kern).
- **Schermen:** de melding van het toestel.
- **Routes, functie of taak:** `sw.js:88-131`; `GET /api/v1/push` en `POST /api/v1/push` bij `pushsubscriptionchange`
  (`sw.js:124-130`).
- **Regels:**
  - Altijd een melding, ook bij een leeg bericht; standaardtitel "DZT Uren" en standaardregel (`sw.js:87-92`).
  - Dezelfde `tag` vervangt de vorige melding (`sw.js:94`).
  - Een knop telt alleen met een link naar een DZT-app (`/…` of `https://….dztechnologies.dev/…`) of naar Google Maps met alleen de
    bestemming; hooguit twee (`sw.js:100-105`).
  - Navigeer opent meteen de kaart-app; een link naar een andere DZT-app opent een eigen venster; anders krijgt een open venster van
    dezelfde origin de focus en navigeert het (`sw.js:107-119`).
  - Een vernieuwde inschrijving heet "vernieuwd toestel" (`sw.js:130`).
- **Gegevens:** geen op het toestel; de inschrijving gaat naar de server.
- **Toets:** `toets.mjs:2575` (de drie luisteraars bestaan).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `push` | `sw.js:88-99` |
| `MAPS`, `dztLink`, `acties` | `sw.js:102-105` |
| `notificationclick` | `sw.js:107-119` |
| `pushsubscriptionchange` | `sw.js:122-131` |
