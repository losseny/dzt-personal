# CAR-06 Contact, proef, certificaat en techneut bij een contract

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een contract de contactpersoon en het contactadres (de enige ontvanger van de Care-mails), de einddatum van een proef, de verloopdatum van het certificaat van de Mobile Server, de vaste techneut en de aanspreekvorm van het rapport vastleggen. Deze velden mogen altijd wijzigen, ook na een factuur.
- **Stand in v1:** aan (`care.mjs:84-101`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven`, via `POST /api/care` en `PUT /api/care/:id` (`care.mjs:150`, `care.mjs:171-175`). Techneut en aanspreekvorm ook via CAR-29 (alleen de eigenaar).
- **Schermen:** het venster Care-contract, kop Care-reis: contactpersoon, contact-e-mail, proef en certificaat; het venster stuurt geen techneut en geen aanspreekvorm (`sales/schermen.js:1866-1871`, `sales/schermen.js:1886-1888`). Het doorloopmenu (CAR-04) en het akkoord (CAR-03) sturen ook techneut en aanspreekvorm.
- **Routes, functie of taak:** `POST /api/care` en `PUT /api/care/:id` met de functies `reisInvoer` en `zetReis` (`care.mjs:87-101`).
- **Regels:** `REIS` = `contact_naam`, `contact_email`, `proef_tot`, `certificaat_tot`, `techneut_id`, `rapport_vorm` (`care.mjs:86`). Contactnaam hooguit 120 tekens; het adres één geldig e-mailadres; de twee datums een datum; de techneut een id; de vorm `je`, `u` of `en` (`care.mjs:88-92`). Lege tekst wordt `null`, tekst wordt getrimd en het adres in kleine letters opgeslagen (`care.mjs:94`, `care.mjs:100`). Een techneut moet in `TEAM` staan: actief, geen agent, met `werk.gebruiken` of `werk.eigen` (`care.mjs:98`, `werk/kern.mjs:459-460`). Alleen meegestuurde velden worden gezet (`care.mjs:96-97`). De migratie keurt het adres ook (`migraties/1134-care-reis.sql:9`).
- **Gegevens:** schrijft `care_contract`; leest `gebruiker`, `rol_permissie`.
- **Toets:** `care/toets.mjs:167` (de velden van de reis, ook na een factuur).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `REIS`, `reisInvoer`, `leegNaarNull`, `zetReis` | `care.mjs:86`, `care.mjs:87`, `care.mjs:94`, `care.mjs:95` |
| Kolommen | `migraties/1134-care-reis.sql:7-11`, `migraties/1221-care-rapport.sql:9-10` |
