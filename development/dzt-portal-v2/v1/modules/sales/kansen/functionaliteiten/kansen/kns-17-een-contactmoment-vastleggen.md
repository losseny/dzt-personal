# KNS-17 Een contactmoment vastleggen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vastleggen dat er contact was (mail, telefoon, meeting, bezoek, bericht of anders) op een dag, met een korte notitie. Dit is de enige weg waarlangs het laatste contact van een kans vooruit gaat.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.schrijven`; nooit het agent-account (`salesdb/kansen.mjs:255-260`).
- **Schermen:** DZT Sales › kans › Contact (`salesapp/salesapp.js:584-589`).
- **Routes, functie of taak:** `POST /api/kansen/:id/contact { opdracht, op, soort, notitie }` (`salesdb/kansen.mjs:318`); `legContactVast` (`salesdb/kansen.mjs:215-230`).
- **Regels:** `opdracht` is een uuid; dezelfde opdracht nog eens maakt niets dubbel en geeft `al: true` (`salesdb/kansen.mjs:216`, `salesdb/kansen.mjs:222-229`). `op` is een dag vanaf 2000-01-01 en niet na vandaag in Amsterdam (`salesdb/kansen.mjs:217`, `salesdb/kansen.mjs:31`). `soort` uit `CONTACT_SOORTEN` (`salesdb/kansen.mjs:21`, `salesdb/kansen.mjs:218`); notitie tot 2000 tekens (`salesdb/kansen.mjs:219`). `laatste_contact` wordt het grootste van de oude waarde en `op`, dus nooit terug (`salesdb/kansen.mjs:225`). Historie `contact` en audit `deal.contact` met opdracht en soort (`salesdb/kansen.mjs:226-227`). Het scherm kiest standaard vandaag en Telefoon (`salesapp/salesapp.js:584`).
- **Gegevens:** schrijft `deal_contact`, `deal` (`laatste_contact`), `deal_historie`, `audit_event`.
- **Toets:** `salesdb/toets-kansen.mjs:73` (C: contactmoment tegenover een administratief veld).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `legContactVast`, `CONTACT_SOORTEN` | `salesdb/kansen.mjs:215`, `salesdb/kansen.mjs:21` |
