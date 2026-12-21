# OFF-20 Klaarzetten in Gmail

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal zet een concept in de eigen Gmail met de PDF als bijlage en de handtekening eronder. Versturen doet de gebruiker
  zelf in Gmail; daarna zet de controle (OFF-21) de offerte op verstuurd.
- **Stand in v1:** aan (`sales.mjs:1210-1230`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` met een gekoppelde Gmail (`sales.mjs:1211-1212`). De koppeling starten kan alleen in Command
  (`app.js:2845-2848`); de Sales-schil linkt daarvoor naar Command (`sales/sales.js:82-83`).
- **Schermen:** knop Klaarzetten in Gmail in het detail (`sales/schermen.js:905-908`); `mailVenster` vult aan, onderwerp en tekst voor
  (`sales/schermen.js:2142-2154`); `conceptVenster` is het formulier (`sales/schermen.js:2180-2206`); `mailKaart` toont daarna de stand
  (`sales/schermen.js:2039-2063`).
- **Routes, functie of taak:** `POST /api/offertes/:id/mailconcept` (`sales.mjs:1210`).
- **Regels:** alleen een concept waarvan de PDF bij de inhoud hoort en (bij een kit-PDF) de controle groen is (`sales.mjs:1214-1216`).
  Hooguit vijf adressen met komma's (`sales.mjs:1217`); onderwerp tot 300 en tekst tot 5000 tekens (`sales.mjs:1218`). Staat er al een
  concept klaar dat nog in Gmail bestaat, dan 409; anders wordt het oude op `weggegooid` gezet (`sales.mjs:1219-1223`). De bestandsnaam volgt
  nummer en versie of het label van de import (`sales.mjs:348`, `sales.mjs:1224`). De rij in `offerte_mail` bewaart aan, onderwerp,
  bestandsnaam, de sha256 van de PDF en het concept-id, nooit de tekst (`sales.mjs:1226-1227`, `migraties/014-offerte-mail.sql:1-3`). De
  database laat één klaarstaand concept per offerte toe (`migraties/014-offerte-mail.sql:22`). Het scherm stelt bij een import het adres onder
  Factuur aan voor en nooit het adres van een eindklant (`sales/schermen.js:2146-2149`). Audit `offerte.mailconcept` (`sales.mjs:1228`).
- **Gegevens:** schrijft `offerte_mail`; leest `offerte`.
- **Toets:** `toets.mjs:1795` (offerte als concept in Gmail).
- **Zekerheid:** `[gecontroleerd]`; wat `gmail.concept` precies doet staat in `gmail.mjs` (module `mail-kern`) en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/mailconcept'` | `sales.mjs:1210` |
| `mailVenster`, `conceptVenster`, `mailKaart` | `sales/schermen.js:2142`, `sales/schermen.js:2180`, `sales/schermen.js:2039` |
