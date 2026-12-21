# MLW-19 De vaste handtekening onder offertes, facturen en opvolgmails

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vaste handtekening van de eigenaar, gemaakt met dezelfde functies als de handtekening van DZT Mail, voor concepten die `gmail.mjs` maakt (Gmail zet zelf geen handtekening onder een concept via de API).
- **Stand in v1:** aan; vaste waarden in de code (`handtekening.mjs:6-14`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; gebruikt door `gmail.mjs` (`gmail.mjs:18`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de constanten `HANDTEKENING_HTML` en `HANDTEKENING_TEKST` (`handtekening.mjs:16-17`), gemaakt met `keurHandtekening` en `maakHandtekening` (`handtekening.mjs:4`, `handtekening.mjs:6`).
- **Regels:** de velden staan hard in de code: naam, functie, telefoon, e-mailadres en links (`handtekening.mjs:7-13`; namen niet overgenomen). Het commentaar zegt dat een wijziging in DZT Mail hier met de hand moet worden overgenomen (`handtekening.mjs:3`).
- **Gegevens:** geen tabel.
- **Toets:** `toets.mjs:1795` (handtekening in het bericht, regel `toets.mjs:1837`).
- **Zekerheid:** `[gecontroleerd]`. Waar `gmail.mjs` de constanten precies gebruikt is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `HANDTEKENING_HTML`, `HANDTEKENING_TEKST` | `handtekening.mjs:16`, `gmail.mjs:18` |
