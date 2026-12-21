# DEC-22 De bundel vastleggen en versturen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** als de bundel klaar is, legt het portaal hem vast in rijen per ontvanger en deel en verstuurt het één keer per verloningsmaand twee soorten mail: aan `vcsw` per medewerker het totaal met een PDF, aan `fleur` het overzicht per bon met de bonbestanden als bijlagen, in delen.
- **Stand in v1:** achter de schakelaar `declaratie_bundel.aan` (beginwaarde `true`, `migraties/1321-declaratie-akkoord.sql:29-30`). Uit: de rijen worden in de stand `schaduw` vastgelegd en er gaat niets weg (`declaraties/bundel.mjs:168-173`).
- **Wie:** het systeem, in de ronde (DEC-23). De adressen komen alleen uit de instelling (`declaraties/bundel.mjs:15`, `declaraties/bundel.mjs:181`).
- **Schermen:** geen eigen scherm; de bundels staan in Bonnen: akkoord (DEC-18).
- **Routes, functie of taak:** `bundel` (`declaraties/bundel.mjs:161-206`); `verdeel` (`declaraties/bundel.mjs:113-122`); `vcswTekst`, `vcswHtml`, `fleurRegel`, `fleurTekst` (`declaraties/bundel.mjs:90-109`); de PDF met `maakPdf` uit `factuur_pdf.mjs` (`server.mjs:199`, `server.mjs:2011`).
- **Regels:**
  - Is er voor de maand al een rij buiten de schaduw, dan wordt niet opnieuw vastgelegd maar alleen verstuurd wat nog `gepland` of `mislukt` is (`declaraties/bundel.mjs:153`, `declaraties/bundel.mjs:162`, `declaraties/bundel.mjs:177`).
  - Niet klaar: `wacht`; geen bonnen: `leeg` (`declaraties/bundel.mjs:163-164`).
  - Rijen: één voor `vcsw` met alle bonnen en voor `fleur` één per deel (`declaraties/bundel.mjs:167`).
  - Delen: op volgorde van datum en id, een nieuw deel zodra de bestanden samen boven `DEEL_MAX` (12 maal 1048576 bytes) komen; een te grote bon krijgt een eigen deel (`declaraties/bundel.mjs:26`, `declaraties/bundel.mjs:113-122`, `declaraties/bundel.mjs:165`).
  - Een schaduwrij wordt bij elke ronde weggegooid en opnieuw berekend; als de schakelaar uit staat en er al een rij is, blijft het bij `schaduw` (`declaraties/bundel.mjs:169-170`).
  - Per rij: geen adres geeft `mislukt` met reden "geen adres"; geen relay of PDF-maker geeft `mislukt` met "geen relay" (`declaraties/bundel.mjs:182-183`).
  - Vóór het versturen gaat de rij op `bezig`; een tweede ronde of een crash stuurt hem niet nog eens (`declaraties/bundel.mjs:184-185`).
  - `vcsw`: per medewerker naam, aantal en totaal, met een PDF; zonder klanten, projecten of omschrijvingen (`declaraties/bundel.mjs:89-101`, `declaraties/bundel.mjs:190-195`).
  - `fleur`: per bon medewerker, datum, soort, omschrijving, bedrag en btw (of "onbekend"), met de bestanden als bijlage met de naam `bon-<id>` (`declaraties/bundel.mjs:103-110`, `declaraties/bundel.mjs:196-198`).
  - De stand na versturen is die van de relay: `geaccepteerd`, `mislukt` of `onbekend`; iets anders wordt `onbekend`; een fout wordt `onbekend` met een korte code (`declaraties/bundel.mjs:201-203`).
  - `mislukt` wordt de volgende ronde opnieuw geprobeerd, `onbekend` en `bezig` niet (`declaraties/bundel.mjs:177`, `declaraties/bundel.mjs:185`).
  - Een bon in een rij buiten de schaduw ligt vast: geen besluit, ongedaan of wijziging meer (`declaraties/bundel.mjs:42-44`).
  - In de teksten staan een voornaam en bedrijfsnaam hard: `declaraties/bundel.mjs:107-108` (namen niet overgenomen).
  - De reden in de tabel is hooguit 120 tekens (`declaraties/bundel.mjs:180`, `migraties/1321-declaratie-akkoord.sql:20`).
- **Gegevens:** schrijft `declaratie_bundel`; leest `declaratie` (ook `bon`), `gebruiker`, `instelling`.
- **Toets:** `declaraties/toets.mjs:112-159` (schaduw, versturen, nooit twee keer, mislukt opnieuw, onbekend niet, geen adres).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bundel` | `declaraties/bundel.mjs:161` |
| `verdeel`, `DEEL_MAX` | `declaraties/bundel.mjs:113`, `declaraties/bundel.mjs:26` |
| `vcswTekst`, `vcswHtml`, `fleurRegel`, `fleurTekst`, `bonNaam` | `declaraties/bundel.mjs:90-110` |
