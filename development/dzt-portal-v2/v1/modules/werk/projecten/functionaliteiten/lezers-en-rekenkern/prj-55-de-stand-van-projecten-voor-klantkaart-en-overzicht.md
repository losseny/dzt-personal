# PRJ-55 De stand van projecten voor de klantkaart en het overzicht

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee leesfuncties die andere modules gebruiken: per project in het portaal de stand, de huidige fase, of alle fases af zijn, de blokkades, de leider, de streefdatum en het aantal open taken; en voor het overzicht de fases die niet af zijn met een streefdatum tot over een week, plus per persoon het aantal open projecttaken.
- **Stand in v1:** `projectStanden` heeft zelf geen vlag; `voorOverzicht` geeft lege lijsten als de vlag `werk` uit staat (`werk/projecten.mjs:91`).
- **Wie:** bepaald door de aanroeper (klantkaart, overzicht).
- **Schermen:** de klantkaart van het team (`klanten/team.mjs:151`), de klantroute (`klanten/routes.mjs:313`), Command (`app.js:8789`), het overzicht (`dag/routes.mjs:906`).
- **Routes, functie of taak:** functies `projectStanden` (`werk/projecten.mjs:75-84`) en `voorOverzicht` (`werk/projecten.mjs:90-102`); `IN_PORTAAL` wordt ook gebruikt door `notitie-dossier.mjs:31` en `verslag/verslag.mjs:27`.
- **Regels:** alleen projecten die in het portaal staan (`IN_PORTAAL`), zodat een urenproject geen "geen leider" krijgt (`werk/projecten.mjs:71-72`, `werk/projecten.mjs:77`). Open taken zijn de projectstappen die niet klaar zijn (`werk/projecten.mjs:80-82`). Het overzicht neemt alleen lopende projecten die niet on hold zijn (`werk/projecten.mjs:95`, `werk/projecten.mjs:99`).
- **Gegevens:** leest `project`, `klant`, `gebruiker`, `projectfase`, `werkitem`, `projectstap`, `projectstap_relatie`.
- **Toets:** `werk/toets.mjs:897-902`, `werk/toets.mjs:1462`; blok `werk/toets.mjs:528`.
- **Zekerheid:** `[gecontroleerd]` voor de functies; de schermen die ze tonen horen bij andere modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectStanden`, `voorOverzicht`, `IN_PORTAAL` | `werk/projecten.mjs:75`, `werk/projecten.mjs:90`, `werk/projecten.mjs:39` |
