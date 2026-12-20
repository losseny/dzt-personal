# HOM-40 Wie is waar

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Per collega een kaart met waar hij is, of hij bezet is en wat hij vandaag heeft. De gebruiker zet zichzelf op kantoor met één knop.
- **Stand in v1:** aan (`portaal/portaal.js:1466-1498`). `[gecontroleerd]`.
- **Wie:** Het menu toont Wie is waar voor elke rol behalve finance, partner, marketing en klant (`dzt-schil.js:684`).
- **Schermen:** `/#wieiswaar`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/profielen`, `GET /api/wieiswaar`, `GET /api/aanwezigheid?kort=1`, `POST /api/aanwezigheid` (`portaal/portaal.js:1473`, `portaal/portaal.js:1488`).
- **Regels:** Een kaart met `grijs` wordt grijs getoond (`portaal/portaal.js:1475`). Bezet toont alleen het tijdvak (`portaal/portaal.js:1478`). De lijst ververst elke 60000 ms zolang `#wieiswaar` open staat en het tabblad zichtbaar is (`portaal/portaal.js:1492-1497`). De tekst op het scherm zegt dat de stand aan het eind van de dag vervalt en dat niet bewaard wordt waar iemand was (`portaal/portaal.js:1489`); dat gedrag staat niet in dit bestand.
- **Gegevens:** Leest via de modules Profiel, Wie is waar en Kantoorscherm.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wieIsWaar`, `WAAR`, `wieKlok` | `portaal/portaal.js:1471`, `portaal/portaal.js:1470`, `portaal/portaal.js:1469` |
