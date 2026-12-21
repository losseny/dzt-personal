# HOM-59 Een Home per sectie: tegels per groep van het menu

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De naam van een groep in het menu opent een scherm met één tegel per onderdeel van die groep dat de gebruiker mag openen. Elke tegel toont een getal en een korte regel als de server die geeft, anders een vaste uitleg.
- **Stand in v1:** aan (`portaal/portaal.js:2459-2482`, `dzt-schil.js:907-911`). `[gecontroleerd]`.
- **Wie:** Iedereen; welke tegels er staan volgt uit `dztSecties`, dat het menu filtert op rol, rechten en de velden uit `GET /api/ik` (`dzt-schil.js:693-694`).
- **Schermen:** `/#sectie/<naam>`; de naam is de groep in kleine letters zonder accenten (`dzt-schil.js:663`). De router laat een naam van één tot twintig kleine letters toe (`portaal/portaal.js:2799`).
- **Routes, functie of taak:** Leest `GET /api/sectie?naam=` (`portaal/portaal.js:2464`; zie HOM-60). Functie: `sectieScherm`.
- **Regels:** Bestaat de sectie niet voor dit account, dan staat er een tekst (`portaal/portaal.js:2461-2462`). Valt de route weg, dan staan de tegels er zonder getal met de vaste uitleg uit `SECTIE_UITLEG` (`portaal/portaal.js:2464`, `portaal/portaal.js:2468-2472`, `portaal/portaal.js:2426-2431`). Een tegel koppelt aan een getal op gelijke `href` (`portaal/portaal.js:2466-2468`). Een tegel met `toon` `let` of `rood` krijgt de klasse `sectie-let` of `sectie-rood` (`portaal/portaal.js:2469`); die geeft een rand links van 3 pixels in de kleur `--warn` of `--bad` (`portaal/portaal.html:268-269`). Hooguit twee grafieken (`portaal/portaal.js:2474`). Het scherm ververst elke 60000 ms stil zolang de hash dezelfde is, het tabblad zichtbaar is, er verbinding is en er geen venster open staat (`portaal/portaal.js:2475-2480`). Is de gebruiker intussen weg geklikt, dan tekent het antwoord niet meer (`portaal/portaal.js:2465`). De groepen in het menu zijn Werk, Sales, Bedrijf, Communicatie, Team en Privé (`dzt-schil.js:664-691`); de route kent alleen de eerste vijf (`sectie/sectie.mjs:14`).
- **Gegevens:** Leest via `GET /api/sectie`; schrijft niets.
- **Toets:** `sectie/toets.mjs` dekt de route, niet het scherm.
- **Zekerheid:** `[gecontroleerd]`; het menu in `dzt-schil.js` is alleen op de regels 660-700 en 907-915 gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sectieScherm`, `sectieKlok`, `SECTIE_UITLEG` | `portaal/portaal.js:2460`, `portaal/portaal.js:2459`, `portaal/portaal.js:2426` |
| `window.dztSecties`, `sectieSlug`, `MODULES` | `dzt-schil.js:693`, `dzt-schil.js:663`, `dzt-schil.js:664` |
| De link op de groepsnaam | `dzt-schil.js:911` |
