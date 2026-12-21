# INK-04 Nu verversen

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de knop Nu verversen draait de labelronde (INK-02, INK-03, INK-05) meteen, zonder te wachten op de drie dagen.
- **Stand in v1:** aan; met de sleutel `inkoopfactuur` op `uit` geeft de route 409 (`inkoop/inkoop.mjs:375`).
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:368`).
- **Schermen:** Geld › Inkoop, knop Nu verversen; daarnaast "Label gelezen: <tijd> (vanzelf eens per 3 dagen)"
  (`sales/schermen.js:1797-1802`).
- **Routes, functie of taak:** `POST /api/inkoopverversen` (`inkoop/inkoop.mjs:367-379`).
- **Regels:**
  - De eigenaar is de gebruiker met het e-mailadres `EIGENAAR` (`inkoop/inkoop.mjs:369`, `server.mjs:944`).
  - `labelRonde` met `forceer: true` en de Gmail-koppeling `labelGmail` (`gmail` in `server.mjs:944`) (`inkoop/inkoop.mjs:371`).
  - Een fout van Gmail geeft 502; in het log alleen een code (`inkoop/inkoop.mjs:371-374`).
  - Status `uit`, `geen_gmail` of `leeg_verdacht` geeft 409 met een vaste tekst (`inkoop/inkoop.mjs:375-377`).
  - Het scherm toont het aantal nieuw en betaald (`sales/schermen.js:1800`).
- **Gegevens:** als INK-02, INK-03 en INK-05.
- **Toets:** `inkoop/toets.mjs:304-306` (404 zonder recht, 409 zonder Gmail).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoopverversen'` | `inkoop/inkoop.mjs:367` |
| Knop Nu verversen | `sales/schermen.js:1798` |
