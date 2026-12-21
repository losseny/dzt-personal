# CMD-04 Navigeren op het adres

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het deel na `#` bepaalt welk scherm getekend wordt (`#naam/arg?query`). Bij elke wijziging van het adres tekent de app het
  nieuwe scherm, onthoudt hij de hoogte waarop je stond en zet hij je daar terug als je terugkomt.
- **Stand in v1:** aan.
- **Wie:** iedereen; het scherm zelf controleert zijn rechten. Een 403 geeft "Geen toegang tot dit onderdeel." (`app.js:397`).
- **Schermen:** alle schermen in `SCHERMEN` (`app.js:368`); zie de tabel in [command.md](../../command.md).
- **Routes, functie of taak:** `toon` (`app.js:369-404`) en de `hashchange`-luisteraars (`app.js:409-416`).
- **Regels:**
  - Een onbekende naam valt terug op `toonUren` (`app.js:391`).
  - Oude adressen `#beheer`, `#tarieven`, `#producten`, `#koppelingen`, `#triage` en `#mail/instellingen` gaan naar hun tabblad onder
    `#instellingen` (`app.js:386-388`).
  - Op het portaal gaat een scherm met een eigen portaalplek daarheen ([CMD-12](../portaal/cmd-12-schermen-doorsturen-naar-het-portaal.md),
    `app.js:389-390`).
  - `?auto=1` in het adres zet de autostand aan op dit toestel en wordt weggehaald (`app.js:376-378`, zie
    [CMD-38](../startscherm/cmd-38-de-autostand.md)).
  - Duurt laden langer dan 150 ms, dan zet de app `aria-busy` (de opmaak dimt), behalve bij stil verversen (`app.js:396-398`).
  - Een nieuw scherm komt binnen met een korte beweging, niet bij minder beweging (`app.js:399-400`).
  - Voor het tekenen sluit de app een open concept en het Kantoor af (`app.js:371-372`); voor de eigenaar zet hij het Chief-paneel
    rechtsonder (`app.js:392`).
  - De vorige hash wordt bewaard voor Terug op een notitie (`app.js:409`).
- **Gegevens:** alleen in het geheugen (`scrollPlek`, `st.vorigeHash`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHERMEN` | `app.js:368` |
| `toon` | `app.js:369-404` |
| Scrollplek en `hashchange` | `app.js:406-416` |
