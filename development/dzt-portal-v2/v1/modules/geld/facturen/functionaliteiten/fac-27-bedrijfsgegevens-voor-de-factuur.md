# FAC-27 Bedrijfsgegevens voor de factuur

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gegevens van het eigen bedrijf die op elke factuur staan lezen en vastleggen: naam, adres, KvK, btw-id, IBAN, BIC, e-mail, telefoon en de standaard betaaltermijn. Zonder naam, adres, KvK, btw-id en IBAN geeft het portaal geen factuur uit.
- **Stand in v1:** aan (`facturen.mjs:663-688`). `[gecontroleerd]`.
- **Wie:** lezen met `beheer.bedrijf` of `factuur.lezen` (`facturen.mjs:665`); schrijven met `beheer.bedrijf` (`facturen.mjs:669`). `beheer.bedrijf` hebben de rollen admin en techlead (`migraties/011-facturen.sql:103`, `migraties/1560-techlead-rechten.sql:10`) en valt niet onder `GELD_RECHT` (`server.mjs:322`).
- **Schermen:** sectie Bedrijfsgegevens (factuur) onder Instellingen in Command, alleen met `beheer.bedrijf`, met de melding wat nog nodig is (`app.js:2569-2586`, `app.js:2899`).
- **Routes, functie of taak:** `GET /api/instellingen` (`facturen.mjs:664`), `PUT /api/instellingen` (`facturen.mjs:668`); `ibanGeldig` (`facturen.mjs:93-101`).
- **Regels:**
  - De gegevens staan in `instelling` onder de sleutel `bedrijf` (`facturen.mjs:165`, `facturen.mjs:685`).
  - Elk veld leeg of tekst tot 500 tekens; wordt getrimd (`facturen.mjs:671-674`).
  - IBAN zonder spaties in hoofdletters en met de controle mod 97; KvK acht cijfers; btw-id in de vorm NL plus negen cijfers, B en twee cijfers; BIC 8 of 11 tekens; e-mail geldig (`facturen.mjs:675-681`, `facturen.mjs:94-101`).
  - Betaaltermijn 0 tot 120 dagen, standaard 30 (`facturen.mjs:682-683`).
  - Opslaan overschrijft alle velden (`facturen.mjs:685`).
  - Audit `instelling.bedrijf` met de namen van de ingevulde velden (`facturen.mjs:686`).
  - De lezer geeft ook de lijst verplichte velden mee (`facturen.mjs:666`).
  - Op het portaal staan deze routes niet in de lijst voor de eigenaar (`server.mjs:279`).
- **Gegevens:** leest en schrijft `instelling`.
- **Toets:** `toets.mjs:641-648`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/instellingen'`, `'PUT /api/instellingen'`, `ibanGeldig` | `facturen.mjs:664`, `facturen.mjs:668`, `facturen.mjs:94` |
| `bedrijfSectie` | `app.js:2570` |
