# RIT-24 Ritten en bonnen in de Uren-app en het menu

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de schermen Ritten en bonnen en Ritten nalopen staan in één bestand dat Command en de Uren-app allebei laden. Command stuurt `#ritten` en `#ritnalopen` door naar de Uren-app; het portaalmenu linkt naar `/urenapp#ritten`.
- **Stand in v1:** aan. In Command doorgestuurd (`app.js:116-121`, `app.js:129-135`); in de Uren-app aan (`urenapp/urenapp.js:1621-1629`). `[gecontroleerd]`.
- **Wie:** Ritten en bonnen met `rit.overzicht`, Ritten nalopen met `rit.eigen` (`urenapp/urenapp.js:1629`, `urenapp/urenapp.js:1712`, `dzt-schil.js:683`, `app.js:246`).
- **Schermen:** Uren-app: Ritten en bonnen in de zijbalk en de lade, alleen met `rit.overzicht`; Ritten nalopen als knop op Mijn week (`urenapp/urenapp.js:1622`, `urenapp/urenapp.js:627`, `urenapp/urenapp.js:1712`). Portaalmenu: Ritten en bonnen in de groep Bedrijf (`dzt-schil.js:683`); de actieve plek bij `/urenapp#rit…` (`dzt-schil.js:698`). Command: menu-items en de tegel in Alles (`app.js:246`, `app.js:562`).
- **Routes, functie of taak:** `RittenSchermen(k)` met `toonRitten` en `toonRitNalopen` (`ritten/schermen.js:7`, `ritten/schermen.js:261`); geserveerd als `/ritten-schermen.js` (`server.mjs:1217`); op het oude urenadres toegestaan in `UREN_SCHIL` (`server.mjs:241`).
- **Regels:**
  - Wat per app verschilt, geeft de app mee in `k`: api, sleutel, venster, sluit, toon, mag, ik, main, naar, tarieven en metAmex (`ritten/schermen.js:3-5`).
  - In de Uren-app linkt Tarieven naar `/command#instellingen/tarieven` op het portaal of naar Command op `app.` (`urenapp/urenapp.js:1626`).
  - Het Amex-blok staat niet op het oude urenadres (`urenapp/urenapp.js:1628`).
  - `#ritten` zonder `rit.overzicht` of `#ritnalopen` zonder `rit.eigen` opent het scherm niet (`urenapp/urenapp.js:1629`).
  - Command stuurt alleen door als het adres een plek in het portaal heeft die de rol daar mag (`app.js:128-135`).
- **Gegevens:** geen eigen; via de routes van RIT-10 en RIT-14.
- **Toets:** geen toets van de schermen gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `RittenSchermen`, `ritS`, `naarRitten`, `ritSchermen`, `portaalPlek` | `ritten/schermen.js:7`, `urenapp/urenapp.js:1625`, `urenapp/urenapp.js:1629`, `app.js:1959`, `app.js:117` |
