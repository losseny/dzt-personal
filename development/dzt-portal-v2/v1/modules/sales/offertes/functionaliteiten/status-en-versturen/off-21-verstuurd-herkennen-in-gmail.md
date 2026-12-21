# OFF-21 Verstuurd herkennen in Gmail

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak en de knop Nu controleren kijken of een klaargezet concept (OFF-20) is verstuurd. Staat precies deze PDF in
  Verzonden en is de offerte niet gewijzigd, dan gaat de offerte op verstuurd langs dezelfde weg als de knop. Wijkt iets af, dan krijgt de rij
  de stand `afwijkend` met de reden en beslist de gebruiker. Is het concept weg en na een wachttijd niet in Verzonden, dan `weggegooid`.
- **Stand in v1:** aan; de taak draait alleen als `UREN_PG` niet gezet is (`server.mjs:2262`, `server.mjs:2353-2357`). `[gecontroleerd]`.
- **Wie:** de knop met `offerte.lezen` (`sales.mjs:1232`); de wissel gebeurt met de rechten van wie het concept klaarzette, uit de database
  gelezen (`sales.mjs:380-383`).
- **Schermen:** `mailKaart` met de standen Staat klaar, Verstuurd via Gmail, Verstuurd maar het klopt niet helemaal; daarnaast Concept staat nog in
  Gmail bij een offerte die al verder is (`sales/schermen.js:2039-2063`); knop Nu controleren (`sales/schermen.js:2043-2046`).
- **Routes, functie of taak:** taak `offertemail`, soort regel, elke `300_000` ms (`server.mjs:2353`, `achtergrond.mjs:45`);
  `POST /api/offertes/:id/mailcontrole` (`sales.mjs:1231`); `controleerOfferteMails` (`sales.mjs:358-393`).
- **Regels:** alleen rijen met stand `klaar` (`sales.mjs:359`). De wachttijd voor weggegooid is 30 minuten (`sales.mjs:358`). Redenen voor
  afwijkend: een andere PDF, intussen een nieuwe versie, de offerte gewijzigd na het klaarzetten, of al op een andere status met een andere
  PDF (`sales.mjs:372-376`). Bij verstuurd: de offerte gaat via `statusWissel` naar verstuurd als hij nog concept is, de rij krijgt het
  verzendmoment en het bericht-id, audit `offerte.verstuurd_gezien` (`sales.mjs:383-385`). Een fout per rij stopt de rest niet
  (`sales.mjs:390`). Zonder Gmail geeft de knop 503 (`sales.mjs:1233`).
- **Gegevens:** leest en schrijft `offerte_mail`; schrijft via `statusWissel` `offerte` en `offerte_versie`; leest `gebruiker`, `rol_permissie`.
- **Toets:** `toets.mjs:1795`.
- **Zekerheid:** `[gecontroleerd]`; `volgConcept` in `gmail.mjs` (module `mail-kern`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `controleerOfferteMails`, `'POST /api/offertes/:id/mailcontrole'` | `sales.mjs:358`, `sales.mjs:1231` |
| `elke('offertemail', …)` | `server.mjs:2353` |
| `volgConcept` (andere module) | `gmail.mjs`, aangeroepen op `sales.mjs:363` |
