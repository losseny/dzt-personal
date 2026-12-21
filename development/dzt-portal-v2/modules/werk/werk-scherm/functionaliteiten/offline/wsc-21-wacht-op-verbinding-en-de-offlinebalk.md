# WSC-21 Wacht op verbinding en de offlinebalk

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder de kop staat een balk zodra er iets te melden is: offline met de tijd van de kopie, wat wacht, wat aandacht vraagt, een verlopen aanmelding of een ander account. Het scherm Wacht op verbinding toont alles wat nog verstuurd moet worden, wat mislukte en de botsingen, met de hele inhoud en de knoppen Opnieuw, Weggooien en Nu versturen, plus de projecten die op het toestel staan.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen; het scherm toont alleen de items van het eigen account (`werk/offline.js:423`).
- **Schermen:** de balk `.offline-balk` (`werk/scherm.js:108-109`, `werk/werk.html:375-376`); `#uitbak` (`werk/scherm.js:152-185`, `werk/scherm.js:4992`).
- **Routes, functie of taak:** `OFFLINE.bijWijziging` (`werk/scherm.js:116-130`), `uitbak` (`werk/scherm.js:152`), `OFFLINE.lijst`, `opnieuw`, `weggooien`, `kies`, `speel`, `projecten` (`werk/offline.js:420-432`).
- **Regels:**
  - De balk: "Offline · bewaard <tijd>", de laatste drie dagen met hoeveel dagen het nog te zien is; "Log opnieuw in om te versturen"; "Er is een ander account aangemeld: herlaad"; "Versturen lukt niet: <reden>"; "<n> wacht(en) op verbinding"; "<n> vraagt/vragen aandacht" (mislukt plus botsing). Zonder iets te melden is de balk weg (`werk/scherm.js:117-124`).
  - Per item: soort, tijd, het project, de hele inhoud (bij documentatie per veld de waarde), bij een foto een voorbeeld (`werk/scherm.js:160-166`).
  - Wachtend met een eerdere fout: "Nog niet aangekomen (<reden>); probeert het vanzelf opnieuw" en Weggooien; mislukt: "Lukte niet: <reden>" met Opnieuw en Weggooien; Weggooien vraagt bevestiging en zegt dat de tekst nergens anders staat (`werk/scherm.js:167-170`).
  - Nu versturen staat er alleen als er iets wacht en het toestel online is (`werk/scherm.js:181`).
  - Het scherm tekent zichzelf opnieuw als de stand verandert (`werk/scherm.js:128`).
  - De link naar Wacht op verbinding werkt ook als de start mislukte (`werk/scherm.js:5048`).
- **Gegevens:** IndexedDB `uit`, `project`.
- **Toets:** `werk/toets-offline.mjs:140-143`, `werk/toets-offline.mjs:184-185`, `werk/toets-offline.mjs:229`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offlineBalk`, `bijWijziging` | `werk/scherm.js:108`, `werk/scherm.js:116` |
| `uitbak` | `werk/scherm.js:152` |
