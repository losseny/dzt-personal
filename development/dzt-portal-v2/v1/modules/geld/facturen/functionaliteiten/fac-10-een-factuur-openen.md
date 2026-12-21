# FAC-10 Een factuur openen

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één factuur met kop, klantgegevens, regels en totalen, plus de laatste mail, een voorstel en een keuzelijst voor de ontvanger, of Gmail gekoppeld is en de taal van de mail.
- **Stand in v1:** aan (`facturen.mjs:302-324`). In Command op `#factuur/<id>` (`app.js:368`); op het portaal op `/sales#factuur/<id>` (`sales/sales.js:148`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:303`); bewerken op het scherm alleen met `factuur.schrijven` en zolang het een concept is (`sales/schermen.js:1912`).
- **Schermen:** `toonFactuur` (`sales/schermen.js:1910-2004`): knoppen, mailkaart, betaling, Exact, de link naar de offerte, de verwijzing bij een creditnota, de kop en de regeltabel.
- **Routes, functie of taak:** `GET /api/facturen/:id` (`facturen.mjs:302`); `detail` (`facturen.mjs:183-197`).
- **Regels:**
  - `detail` geeft de factuur zonder de PDF zelf, met `heeft_pdf`, klantgegevens (juridische naam, factuuradres of anders adres, btw-nummer, KvK, btw-behandeling, taal, factuurmail), het nummer van de gecrediteerde factuur en van de offerte (`facturen.mjs:184-188`, `facturen.mjs:195`).
  - Regels met datum, duur, taak, medewerker, notitie en km uit het uur of de rit, gesorteerd op `volgorde`, datum en id (`facturen.mjs:190-194`); totalen met `totalen` (`facturen.mjs:196`).
  - `mail`: de laatste rij uit `factuur_mail` (`facturen.mjs:305-306`).
  - `mail_aan_voorstel`: de vaste factuurmail van de klant, anders het laatst gebruikte adres van een factuur- of offertemail aan die klant (`facturen.mjs:307-311`).
  - `mail_aan_opties`: de factuurmail, eerdere factuur- en offerteadressen (nieuwste eerst) en de contactpersonen van de klant, zonder dubbele, hooguit tien (`facturen.mjs:312-319`).
  - `taal`: die uit de snapshot van een uitgegeven factuur, anders die van de klant, anders `nl` (`facturen.mjs:321-322`).
  - Een factuur die niet bestaat: 404 (`facturen.mjs:189`).
- **Gegevens:** leest `factuur`, `factuur_regel`, `klant`, `project`, `offerte`, `uur`, `taak`, `gebruiker`, `rit`, `factuur_mail`, `offerte_mail`, `klant_contact`.
- **Toets:** `toets.mjs:1944-1947` (de factuurmail gaat voor; de keuzelijst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/facturen/:id'`, `detail` | `facturen.mjs:302`, `facturen.mjs:183` |
| `toonFactuur` | `sales/schermen.js:1910` |
