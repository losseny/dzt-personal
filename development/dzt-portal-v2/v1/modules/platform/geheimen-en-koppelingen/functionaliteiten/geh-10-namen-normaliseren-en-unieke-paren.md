# GEH-10 Namen normaliseren en unieke paren bepalen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee rekenfuncties: een naam omzetten naar een vergelijkingssleutel en bepalen welke interne en externe namen precies één keer aan beide kanten voorkomen.
- **Stand in v1:** aan.
- **Wie:** geen recht; rekenfuncties.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `normaliseer(naam)` (`koppeling.mjs:70-74`) en `exacteParen(intern, extern)` (`koppeling.mjs:77-85`).
- **Regels:** `normaliseer`: accenten eraf, kleine letters, een vaste lijst rechtsvormen eruit, alles wat geen letter of cijfer is wordt een spatie (`koppeling.mjs:71-73`). `exacteParen`: telt per sleutel hoe vaak hij intern en extern voorkomt en geeft alleen een paar als de sleutel niet leeg is en aan beide kanten één keer voorkomt (`koppeling.mjs:78-84`). Het commentaar zegt dat de sleutel alleen voor voorstellen is (`koppeling.mjs:69`). `normaliseer` wordt ook door andere modules gebruikt (zie [koppelingen](../koppelingen.md)).
- **Gegevens:** geen.
- **Toets:** de zelftoets `node koppeling.mjs --toets` (`koppeling.mjs:169-179`; de voorbeeldnamen in de toets zijn niet overgenomen), in de keten (`package.json:18`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `normaliseer`, `exacteParen` | `koppeling.mjs:70`, `koppeling.mjs:77` |
