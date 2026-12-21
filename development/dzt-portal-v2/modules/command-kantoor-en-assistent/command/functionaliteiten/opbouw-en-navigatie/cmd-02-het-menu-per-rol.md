# CMD-02 Het menu per rol

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het menu toont alleen de schermen waarvoor de gebruiker rechten heeft. Bovenaan zonder kopje Open (of Je dag), Team, Mail,
  Uren en Facturen; daaronder de rest; onderaan Instellingen. Op de telefoon staan de bovenste items in de onderbalk met een icoon en
  opent Menu de lade met de rest. Onderaan de zijbalk staan de naam, de rol, Uitloggen (alleen met een eigen Google-sessie) en de knop
  `?` voor hulp.
- **Stand in v1:** aan. Op het portaal blijft alleen Home en Werklijst over, omdat het portaal zijn eigen menu heeft (`app.js:262-264`).
- **Wie:** per item een recht of een vlag van `/api/ik` (`app.js:240-260`); zie de tabel Wie mag wat in [command.md](../../command.md).
- **Schermen:** zijbalk `#nav`, lade `#nav2`, onderbalk `#onderbalk` (`index.html:1858`, `index.html:1862`, `index.html:1867`).
- **Routes, functie of taak:** `menu()` (`app.js:233-325`); geen eigen route.
- **Regels:**
  - Zonder `st.ik` geen menu (`app.js:234`).
  - Items met een pad dat met `/` begint (zoals `/learning`) zijn een gewone link; andere items worden `#naam`, of op het portaal de
    portaalplek (`app.js:281`, `naarPortaal` op `app.js:115`).
  - Het actieve item volgt het scherm, met een tabel voor schermen die onder een ander item vallen (`app.js:266-268`).
  - Een kopje klapt in en onthoudt dat per apparaat in `localStorage` `menu-groepen`; het kopje van het actieve scherm staat altijd
    open (`app.js:284-289`, `app.js:328-331`). In de huidige groepen heeft alleen een benoemd kopje die knop; de groepen staan zonder
    naam (`app.js:240`, `app.js:245`, `app.js:260`).
  - Mijn uren brengt terug naar de eigen, huidige week, ook vanuit de week van een collega (`app.js:272-276`).
  - Een rode stip op de menuknop als ergens iets dringends openstaat (`app.js:299-302`).
  - Boven 1080 px sluit de lade vanzelf (`app.js:364`).
- **Gegevens:** `localStorage` `menu-groepen`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `menu`, de groepen | `app.js:233`, `app.js:236-261` |
| Op het portaal | `app.js:264` |
| Onderbalk | `app.js:292-298` |
| `leesGroepen`, `zetDicht` | `app.js:328-331` |
| Menuknop en lade | `app.js:360-364` |
