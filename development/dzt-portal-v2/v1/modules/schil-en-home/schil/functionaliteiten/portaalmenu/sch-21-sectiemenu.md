# SCH-21 Het sectiemenu: streepjes per sectie van het scherm

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een lang scherm staat tegen het hoofdmenu een rij streepjes, één per sectie. De sectie waar je bent is gemarkeerd; een klik scrolt erheen; de namen verschijnen bij aanwijzen.
- **Stand in v1:** aan; geen flag; alleen op een pagina met `body.dzt-venster` en een `<main>` (`dzt-schil.js:1328-1329`) en alleen op de computer (`dzt-app.css:614-615`). `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** de pagina's met `dzt-venster`: `index.html`, `learning.html`, `portaal/portaal.html`, `urenapp/urenapp.html`, `werk/werk.html`, `sales/sales.html`, `salesapp/salesapp.html`, `marketing/marketing.html` en `klantportaal/mijn.html` (gezocht op `dzt-venster` in de HTML-bestanden).
- **Routes, functie of taak:** geen route. Het blok op `dzt-schil.js:1326-1374`.
- **Regels:** de secties zijn de zichtbare `h2`-koppen en de koppen van `details.card` in `main`, met een naam van ten hoogste 60 tekens, ten hoogste 14 (`dzt-schil.js:1337`). Het menu staat er alleen bij minstens drie secties en een pagina die hoger is dan 1,3 keer het venster (`dzt-schil.js:1339`). De huidige sectie is de laatste kop die minder dan 160 px van de bovenkant staat; onderaan de pagina de laatste (`dzt-schil.js:1360-1361`). Een klik scrolt naar de kaart van de kop, 84 px onder de bovenkant (`dzt-schil.js:1348`). Het menu wordt 200 ms na een wijziging in `main` of van de vensterbreedte opnieuw opgebouwd (`dzt-schil.js:1369-1370`). Het commentaar bovenaan zegt dat het menu bij scrollen uitschuift (`dzt-schil.js:1324`); de code doet dat niet meer (`dzt-schil.js:1367`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden (gezocht op `sectiemenu`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bouw`, `markeer` | `dzt-schil.js:1336`, `dzt-schil.js:1356` |
| `.sectiemenu` | `dzt-app.css:614` |
