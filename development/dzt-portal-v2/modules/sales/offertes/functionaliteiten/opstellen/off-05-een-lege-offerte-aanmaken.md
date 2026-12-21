# OFF-05 Een lege offerte aanmaken

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuw concept voor een klant, eventueel gekoppeld aan een kans, met een volgnummer per jaar. Dezelfde functie maakt het
  concept bij de wizard, bij het opstellen en bij het offerteconcept uit de mail.
- **Stand in v1:** aan (`sales.mjs:720`). Het scherm roept deze route niet los aan: de knop Nieuwe offerte opent de wizard (OFF-06,
  `sales/schermen.js:349`). Op het portaal staat `POST /api/offertes` bewust niet open (`server.mjs:278-279`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:720`).
- **Schermen:** geen eigen scherm; via de wizard, de calculatie en de teamkoppeling.
- **Routes, functie of taak:** `POST /api/offertes` (`sales.mjs:720`); functie `nieuweOfferte` (`sales.mjs:415-433`).
- **Regels:** een klant is nodig en moet actief zijn (`sales.mjs:416`, `sales.mjs:420-421`). Een kans moet uit de lijst komen: `kans-<id>`,
  een kaal getal of een Notion-link of -id (`sales.mjs:396-408`, `sales.mjs:417-418`). De tabel `offerte` wordt vergrendeld zodat twee
  gelijktijdige offertes niet hetzelfde nummer krijgen (`sales.mjs:423`). Het nummer is `OF-<jaar><volgnr>` met minstens twee cijfers
  (`sales.mjs:426`). Geldig tot is vandaag plus dertig dagen (`sales.mjs:429`). Factuur aan is naam en adres van de klant; de opmerkingen
  krijgen de standaard garantietekst in de taal (`sales.mjs:58-61`, `sales.mjs:430`). Een migratie koppelt een kans vanzelf als precies één
  kans van de klant het nummer als document-id heeft (trigger, `migraties/1280-offerte-kans-koppelen.sql:9-21`). Audit `offerte.aangemaakt`
  (`sales.mjs:431`).
- **Gegevens:** schrijft `offerte`; leest `klant`, `deal`.
- **Toets:** `toets.mjs:1404-1409`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes'`, `nieuweOfferte`, `kansRef` | `sales.mjs:720`, `sales.mjs:415`, `sales.mjs:400` |
| `STANDAARD` (opmerkingen) | `sales.mjs:58` |
| Trigger `offerte_kans_koppel` | `migraties/1280-offerte-kans-koppelen.sql:15` |
