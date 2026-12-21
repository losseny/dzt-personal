# PUI-17 Ondertekenen op het toestel

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant tekent op het toestel van de collega met naam, bedrijf of functie en een handtekening in een tekenvlak; daarna liggen de punten vast en staat het opleverrapport als PDF in Reports bij het project.
- **Stand in v1:** per project en achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`; de aangemelde collega staat in het rapport als opgeleverd door (`oplevering/oplevering.mjs:255`).
- **Schermen:** het vak Ondertekenen op `/oplevering` met het tekenvlak van 600 bij 200 (vinger, pen of muis, één aanraking tegelijk), Wis handtekening en Onderteken en maak rapport (`oplevering/scherm.js:15-30`, `oplevering/scherm.js:131-163`).
- **Routes, functie of taak:** `POST /api/oplevering/:id/tekenen` (`oplevering/oplevering.mjs:374-383`); `vastleggen` (`oplevering/oplevering.mjs:240-268`), `pngUit` en `leegVlak` (`oplevering/oplevering.mjs:71-98`), `standVan` (`oplevering/oplevering.mjs:66-68`).
- **Regels:**
  - Het scherm controleert eerst: een punt in het rapport, elk punt een uitkomst (springt naar het eerste open punt), een naam van minstens 2 tekens, een getekend vlak en een verbinding (`oplevering/scherm.js:146-151`).
  - Vlak voor het tekenen haalt het scherm de lijst opnieuw op; is hij anders dan wat er staat, dan eerst opnieuw nalopen (`oplevering/scherm.js:154-157`).
  - De server eist: nog niet vastgelegd (409), naam 2 tot 120 tekens, namens hooguit 120 tekens, een PNG als data-URL van 200 tot 200000 bytes met de juiste kop en geen leeg vlak (`oplevering/oplevering.mjs:376-381`, `oplevering/oplevering.mjs:37`, `oplevering/oplevering.mjs:71-77`). Een leeg vlak herkent hij alleen bij RGBA 8 bit zonder interlace; een PNG die hij niet kan lezen gaat door (`oplevering/oplevering.mjs:79-98`).
  - De stand (sha256 van de punten in het rapport met uitkomst en opmerking, de algemene opmerking en de extra regels) moet gelijk zijn aan die van het scherm, anders 409; geen punt in het rapport of een punt zonder uitkomst geeft 422 (`oplevering/oplevering.mjs:241-249`, `oplevering/oplevering.mjs:66-68`).
  - Eerst het rapport maken zonder slot, dan vergrendelen en opnieuw controleren (`oplevering/oplevering.mjs:250-256`).
  - Het rapport komt in `klant_document` (soort `rapport`, bron `oplevering`, titel `Opleverrapport <project>`); de oplevering krijgt tijd, naam, namens, handtekening, wie opleverde, de `snapshot` en het document (`oplevering/oplevering.mjs:258-261`). Zicht `openbaar` (`migraties/1430-klantstand-en-zicht.sql:16`).
  - Audit `document.opgeslagen` en `oplevering.getekend` met het aantal punten en restpunten (`oplevering/oplevering.mjs:262-264`). Daarna het mailvoorstel (PUI-22).
  - Het verzoek mag hooguit 300000 bytes zijn (`server.mjs:1621`).
- **Gegevens:** schrijft `oplevering`, `klant_document`; leest de bronnen van PUI-12.
- **Toets:** `oplevering/toets.mjs:26` (leeg vlak), `oplevering/toets.mjs:172`, `oplevering/toets.mjs:179`, `oplevering/toets.mjs:222`.
- **Zekerheid:** `[gecontroleerd]`; de documentlaag `werk/projectdoc-rapport.mjs` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/oplevering/:id/tekenen'`, `vastleggen`, `pngUit`, `leegVlak`, `standVan` | `oplevering/oplevering.mjs:374`, `oplevering/oplevering.mjs:240`, `oplevering/oplevering.mjs:71`, `oplevering/oplevering.mjs:83`, `oplevering/oplevering.mjs:66` |
| `tekenvlak`, de knop Onderteken | `oplevering/scherm.js:16`, `oplevering/scherm.js:142` |
