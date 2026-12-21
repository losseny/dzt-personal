# CMD-06 Alles: elk scherm op één plek

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met alle schermen en losse schillen als kaarten, in zeven groepen (Je dag en mail, Klanten en sales, Support en
  projecten, Team, Uren en geld, Privé, Automatisering en instellingen), elk met een korte zin en waar van toepassing een teller.
- **Stand in v1:** aan op app.; op het portaal doorgestuurd naar Home `/` (`app.js:117`).
- **Wie:** het menu-item alleen voor de eigenaar (`app.js:245`); per kaart een eigen voorwaarde in de vijfde kolom (`app.js:526`).
  Kaarten zonder voorwaarde staan er voor iedereen die het adres opent.
- **Schermen:** `#alles` (`toonAlles`, `app.js:577-585`).
- **Routes, functie of taak:** geen eigen route; de tellers komen uit `st.tel` ([CMD-03](cmd-03-tellers-van-wat-openstaat.md)).
- **Regels:**
  - Alleen links; de lijst staat vast in `ALLES` (`app.js:528-576`).
  - Een groep zonder zichtbare kaart valt weg (`app.js:581-582`).
  - In de lijst staan ook de naam van een collega en de link `/api/wisprkoppel` (`app.js:554`, `app.js:575`; namen niet overgenomen).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ALLES` | `app.js:528-576` |
| `toonAlles` | `app.js:577-585` |
