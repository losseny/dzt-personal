# INK-06 Lees uit PDF op een klik

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar laat de PDF van één factuur opnieuw lezen. Alleen lege velden worden gevuld; de status verandert niet.
- **Stand in v1:** aan; zonder Gmail-koppeling van de eigenaar 409 (`inkoop/inkoop.mjs:385`).
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:382`).
- **Schermen:** Geld › Inkoop, knop Lees uit PDF bij een rij die niet betaald is en een Gmail-gesprek heeft
  (`sales/schermen.js:1752-1756`).
- **Routes, functie of taak:** `POST /api/inkoop/:id/pdf` (`inkoop/inkoop.mjs:381-390`); daarin `vulUitPdf` (INK-05).
- **Regels:**
  - Een schaduwrij of een onbekend id geeft 404 (`inkoop/inkoop.mjs:383`).
  - Een fout van Gmail geeft 502; in het log alleen een code (`inkoop/inkoop.mjs:386-389`).
  - De route geeft de `code` terug; het scherm toont "Uit de PDF gelezen" bij `ok`, anders "Deels uit de PDF gelezen: vul de rest aan"
    (`sales/schermen.js:1754`).
  - Anders dan de ronde kijkt de route niet naar de status: ook een betaalde rij kan gelezen worden; het scherm toont de knop daar niet
    (`inkoop/inkoop.mjs:383`, `sales/schermen.js:1752`).
- **Gegevens:** als INK-05.
- **Toets:** `inkoop/toets.mjs:388-390` (404 voor een collega, 409 zonder Gmail).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoop/:id/pdf'` | `inkoop/inkoop.mjs:381` |
| Knop Lees uit PDF | `sales/schermen.js:1752` |
