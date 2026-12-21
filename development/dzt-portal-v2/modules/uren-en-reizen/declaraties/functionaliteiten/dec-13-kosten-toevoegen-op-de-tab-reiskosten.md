# DEC-13 Kosten toevoegen op de tab Reiskosten

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de tab Reiskosten van een project voegt iemand een eigen bon toe op dat project: soort, datum, omschrijving, bedrag, btw, betaald met en een foto of PDF. De bon komt bij zijn bonnen in Uren.
- **Stand in v1:** aan op het portaal (`server.mjs:239`, `server.mjs:276`); op de hosts van Werk geeft de route 404, omdat `declaraties` niet in `WERK_PAD` staat (`server.mjs:250`, `server.mjs:1339`) `[gecontroleerd]`. Of de tab op die hosts te openen is, hoort bij de module Ritten en reiskosten.
- **Wie:** `decl.eigen`, op eigen naam (`declaraties.mjs:83`). Wie de tab ziet, bepaalt de module Ritten en reiskosten (RIT-29).
- **Schermen:** knop Kosten toevoegen op de tab Reiskosten (`werk/scherm.js:3879`); het blad `kostenBlad` (`werk/scherm.js:3908-3931`).
- **Routes, functie of taak:** `POST /api/declaraties` (`werk/scherm.js:3928`).
- **Regels:**
  - Soorten zonder materiaal en brandstof (`werk/scherm.js:3910`); betaald met zonder tankpas (`werk/scherm.js:3913`); bij verzending springt betaald met op zakelijk (`werk/scherm.js:3915`).
  - De datum is niet later dan vandaag (`werk/scherm.js:3911`).
  - Het bestand wordt niet verkleind; boven 6 MB weigert het scherm (`werk/scherm.js:3924-3927`). Het type is dat van de browser; de server keurt de inhoud (DEC-02).
  - Zonder idempotentiesleutel verstuurd (`werk/scherm.js:3928`), anders dan in Command (`app.js:1938`).
- **Gegevens:** schrijft `declaratie` via DEC-02.
- **Toets:** geen toets van dit blad gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kostenBlad`, `REIS_LABEL` | `werk/scherm.js:3908`, `werk/scherm.js:3904` |
| `WERK_PAD` | `server.mjs:250` |
