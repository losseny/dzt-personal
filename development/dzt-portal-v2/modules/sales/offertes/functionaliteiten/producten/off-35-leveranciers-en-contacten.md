# OFF-35 Leveranciers en contacten

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** leveranciers (code, naam, merken, website, klantnummer, notitie, actief) en hun contacten (naam, rol, e-mail, telefoon, aanhef,
  of ze prijsaanvragen krijgen als aan of cc, plus de bron van het adres). De prijsaanvraag van het Kantoor gebruikt deze lijst.
- **Stand in v1:** aan (`producten.mjs:391-459`). `[gecontroleerd]`.
- **Wie:** lezen met `tarief.lezen`, schrijven met `tarief.schrijven` (`producten.mjs:394`, `producten.mjs:401`, `producten.mjs:417`,
  `producten.mjs:445`): dus alleen het account van de eigenaar (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** `leverancierDeel` in `toonProducten` (`app.js:2672`, `app.js:2744-2783`).
- **Routes, functie of taak:** `GET /api/leveranciers` (`producten.mjs:393`), `POST /api/leveranciers` (`producten.mjs:400`),
  `POST /api/leveranciercontacten` (`producten.mjs:416`), `PUT /api/leveranciercontacten/:id` (`producten.mjs:444`).
- **Regels:** een leverancier heeft een id in kleine letters (2 tot 30) en een naam; hooguit twintig merken; leeg merken betekent alles
  (`producten.mjs:402-405`, `migraties/1587-leveranciers.sql:9`). Een contact heeft een naam, een bron van soort mailgeschiedenis,
  klantkaart of contactpagina met uitleg; een adres is nodig als hij prijsaanvragen krijgt (`producten.mjs:419-420`). Bij bron mailgeschiedenis of
  klantkaart kijkt de server vóór het schrijven of het adres daar echt staat, anders 400 (`producten.mjs:423-431`). Een adres staat één keer
  per leverancier en er is hooguit één actief contact op aan (`producten.mjs:432-434`, `producten.mjs:452-453`,
  `migraties/1587-leveranciers.sql:34-35`). Wijzigen kan alleen rol, telefoon, aanhef, prijsaanvraag en actief; een ander adres is een nieuw
  contact (`producten.mjs:443-451`). Weghalen is actief uit, nooit wissen (`migraties/1587-leveranciers.sql:2-4`). Na elke wijziging laadt
  `laadLeveranciers` de levende lijst opnieuw (`producten.mjs:413`, `producten.mjs:440`, `producten.mjs:457`). Audit
  `leverancier.aangemaakt` of `leverancier.gewijzigd`, `leverancier.contact`, `leverancier.contact_gewijzigd` (`producten.mjs:412`,
  `producten.mjs:439`, `producten.mjs:456`). De migratie vult leveranciers en contacten met namen en adressen (namen niet overgenomen,
  `migraties/1587-leveranciers.sql:37-40` en verder).
- **Gegevens:** `leverancier`, `leverancier_contact`; leest `mail_messages`, `klant_contact`.
- **Toets:** `toets.mjs:1764`.
- **Zekerheid:** `[gecontroleerd]`; het gebruik van de lijst in `kantoor/leveranciers.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/leveranciers'`, `'POST /api/leveranciers'`, `'POST /api/leveranciercontacten'`, `'PUT /api/leveranciercontacten/:id'` | `producten.mjs:393`, `producten.mjs:400`, `producten.mjs:416`, `producten.mjs:444` |
| `leverancierDeel` | `app.js:2744` |
| `laadLeveranciers` (andere module) | `kantoor/leveranciers.mjs`, `producten.mjs:10` |
