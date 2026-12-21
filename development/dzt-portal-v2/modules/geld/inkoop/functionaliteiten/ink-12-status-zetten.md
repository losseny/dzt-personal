# INK-12 Status zetten: Gecontroleerd, Betaald, Ongedaan

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een factuur op Gecontroleerd of Betaald, maakt dat ongedaan vanuit de melding, of zet een betaalde factuur
  terug naar Gecontroleerd.
- **Stand in v1:** aan.
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:393`).
- **Schermen:** Geld › Inkoop: knoppen Gecontroleerd (bij Nieuw), Betaald (niet betaald), Terug naar Gecontroleerd (bij Betaald, met
  een vraag om bevestiging); Ongedaan in de melding na elke klik (`sales/schermen.js:1711-1721`, `sales/schermen.js:1758-1767`).
- **Routes, functie of taak:** `POST /api/inkoop/:id/status` (`inkoop/inkoop.mjs:392-412`).
- **Regels:**
  - De status moet in `STATUSSEN` staan (`nieuw`, `gecontroleerd`, `betaald`); `row_version` is verplicht en moet gelijk zijn, anders
    409 (`inkoop/inkoop.mjs:16`, `inkoop/inkoop.mjs:394-397`).
  - De rij wordt vergrendeld (`FOR UPDATE`); een schaduwrij geeft 404 (`inkoop/inkoop.mjs:395-396`).
  - Staat hij al zo, dan verandert er niets (`inkoop/inkoop.mjs:398`).
  - Elke overgang mag, ook rechtstreeks van Nieuw naar Betaald en van Betaald naar Nieuw (`inkoop/inkoop.mjs:394-406`). De CHECK in de
    tabel eist dat Betaald een `betaald_op` heeft en dat Nieuw geen `gecontroleerd_op` en geen `betaald_op` heeft
    (`migraties/1059-inkoopfactuur.sql:28-29`).
  - Naar Nieuw wist wie en wanneer gecontroleerd; naar Gecontroleerd zet wie en nu; naar Betaald zet wie, nu en `betaald_bron` `knop`;
    weg van Betaald wist de betaalvelden (`inkoop/inkoop.mjs:400-403`).
  - Naar Betaald met een Gmail-gesprek zet `label_nog_aan` (INK-17 haalt het label dan weg); elke statuswissel wist `label_poging_op`
    (`inkoop/inkoop.mjs:404-405`).
  - Naar Betaald plant de Exact-mail met bron `knop` (INK-16); weg van Betaald laat een geplande mail vervallen
    (`inkoop/inkoop.mjs:407-409`).
  - Audit `inkoop.status` met de nieuwe en de oude status (`inkoop/inkoop.mjs:410`).
  - Een batch verandert de status niet (INK-13).
- **Gegevens:** schrijft `inkoopfactuur`, `inkoop_exact`.
- **Toets:** `inkoop/toets.mjs:225-239` (row_version, Ongedaan), `inkoop/toets.mjs:425-444` (Betaald en terug met Exact).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoop/:id/status'` | `inkoop/inkoop.mjs:392` |
| `planExact`, `vervalExact` | `inkoop/exact.mjs:34`, `inkoop/exact.mjs:41` |
| `zet` in het scherm | `sales/schermen.js:1711` |
