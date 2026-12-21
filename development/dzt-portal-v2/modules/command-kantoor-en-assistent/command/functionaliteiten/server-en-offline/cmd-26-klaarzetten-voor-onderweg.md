# CMD-26 Klaarzetten voor onderweg

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een synchronisatie haalt de app vooraf op wat je onderweg zonder verbinding wilt kunnen lezen, één voor één. Andere
  modules leveren hun paden aan via `KLAARZETTEN`.
- **Stand in v1:** aan op app.
- **Wie:** de ingelogde gebruiker; per pad een recht.
- **Schermen:** geen.
- **Routes, functie of taak:** `KLAARZETTEN` (`app.js:5277-5292`) en `klaarzetten` (`app.js:5293-5314`).
- **Regels:**
  - Hooguit eens per 10 minuten, ook over een koude start heen via `localStorage` `dzt-klaargezet-<id>` (`app.js:5297-5298`).
  - Niet in de eerste 8 s na het laden (`app.js:5301`).
  - Een pad met een kopie jonger dan 60 s wordt overgeslagen; de paden worden ontdubbeld (`app.js:5304`, `app.js:5307`).
  - Stopt zodra de stand niet meer online is (`app.js:5308`).
  - Eigen lijst: `/api/ik`, `/api/lijsten`, `/api/timer`; uren, weken, ritten en bonnen van deze week en de drie weken ervoor;
    rittenoverzicht en tarieven; offertes, facturen, geld, producten (`app.js:5278-5290`); daarna de details van de 25 nieuwste
    offertes en facturen (`app.js:5310-5313`).
  - Aangeleverd door andere modules: voorbereiding, briefing en profiel van hooguit acht klanten met de nieuwste notities en hooguit
    dertig notities (`app.js:5320-5329`); de mail: per map de eerste 25 gesprekken (samen hooguit 80) en 20 concepten
    (`app.js:5342-5354`); de werklijst (`app.js:6359`).
- **Gegevens:** IndexedDB `dzt-uren-<id>`: `cache`; `localStorage` `dzt-klaargezet-<id>`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; de bijdrage van de werklijst (`app.js:6359`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KLAARZETTEN`, `klaarzetten` | `app.js:5277-5314` |
| Bijdragen | `app.js:5320`, `app.js:5342`, `app.js:6359` |
