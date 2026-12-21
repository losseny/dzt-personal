# ASS-19 Een conceptofferte opstellen en producten lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude stelt een nieuwe conceptofferte op voor een klant (titel, scope, onderdelen met producten of inkoop) en laat de server de prijzen rekenen en de PDF maken. Claude kan de productdatabase doorzoeken.
- **Stand in v1:** aan in de lokale koppeling; niet op afstand. `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal).
- **Schermen:** geen scherm; het antwoord geeft een link naar `#offerte/<id>` (`mcp.mjs:140`).
- **Routes, functie of taak:** tools `offerte_opstellen` (`mcp.mjs:99-142`; `GET /api/lijsten`, `POST /api/offerteconcept`, `POST /api/offertes/:id/pdf`) en `offerte_producten` (`mcp.mjs:144-153`; `GET /api/producten`).
- **Regels:**
  - De klant op een deel van de naam onder de actieve klanten; precies één moet passen, anders een fout met de namen (`mcp.mjs:133-136`).
  - Hooguit 6 onderdelen, bedragen in hele centen als tekst, opmerkingen hooguit 15, waarschuwingen hooguit 10, verboden woorden hooguit 30 (`mcp.mjs:98`, `mcp.mjs:108-131`).
  - De prijsregels en schrijfregels voor het model staan in de beschrijving van de tool (`mcp.mjs:100-107`); de bedragen daaruit zijn niet overgenomen.
  - Mislukt de PDF, dan staat het concept er al en zegt het antwoord dat het niet opnieuw opgesteld moet worden (`mcp.mjs:138-139`).
  - `offerte_producten` geeft alleen actieve producten, gefilterd op code, naam of fabrikant (`mcp.mjs:149-152`).
- **Gegevens:** via de offerteroutes.
- **Toets:** geen toets gevonden die deze tools aanroept.
- **Zekerheid:** `[gecontroleerd]` voor de tools; het rekenen hoort bij de module Offertes.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerte_opstellen`, `offerte_producten` | `mcp.mjs:99`, `mcp.mjs:144` |
