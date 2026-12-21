# Bank en AMEX: herkomst

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | Dennie | besluit | Geen Exact-koppeling; het portaal levert bestanden aan de boekhouder | `CLAUDE.md:40` |
| 13 oktober 2026 | Dennie | besluit | AMEX-afschrijvingen inlezen naast de ritten ("alle 4") | `migraties/017-ritten-export-factuur-amex.sql:1-2` |
| 14 oktober 2026 | `[onbekend]` | regel | Bankimport CAMT.053 met bronarchief, saldocontrole en één keer per transactie; koppelen aan een factuur alleen op bevestiging | `migraties/021-bank-en-geld.sql:1-4`, `CLAUDE.md` sectie "Geld (module 4, stap 1, 14 okt 2026)" |
| 14 oktober 2026 | `[onbekend]` | regel | Categorieën met een geleerde regel per tegenpartij; een indeling voor inzicht, geen boekhouding | `migraties/022-geld-categorieen.sql:1-3` |
| 14 oktober 2026 | Dennie | besluit | Sterke matches (factuurnummer en bedrag, één kandidaat) meteen op betaald | commentaar `bank.mjs:200-201` |
| 15 oktober 2026 | `[onbekend]` | waarneming | Nooit op `EndToEndId`: een tweede post viel stil weg | `CLAUDE.md:693`, commentaar `bank.mjs:71` |
| 21 oktober 2026 | Dennie | besluit | Geld als tabblad op Facturen | commentaar `sales/schermen.js:991` |
| 26 oktober 2026 | `[onbekend]` | regel | Het tekstbestand van ABN AMRO naast CAMT.053 | commentaar `bank.mjs:87` |
| 24 november 2026 | Dennie | besluit | AMEX per regel zakelijk of privé met project, land en btw; overzicht en vergoeding ("Ja, volgens advies") | `migraties/1291-amex-maand.sql:1-3`, commentaar `amex/amex.mjs:1-8` |
| 24 november 2026 | Dennie | besluit | Per afschriftperiode, niet per kalendermaand ("Ja, per afschrift") | `CLAUDE.md` sectie AMEX per maand, regel 485 |
| 24 november 2026 | Dennie | besluit | Alleen de eigenaar ziet AMEX-regels; finance leest niet meer in (keuze K6) | `migraties/1291-amex-maand.sql:29-30` |
| 25 november 2026 | Dennie | besluit | Geld alleen voor de eigenaar ("alles wat betreft geld is alleen voor mijn ogen", "Alleen ik") | commentaar `server.mjs:320` |
| 30 november 2026 | Dennie | besluit | Het afschrift als PDF inlezen | commentaar `amex/pdf.mjs:1-6` |
| 30 november 2026 | Dennie | gevraagd | Het overzicht als Excel per post met project | commentaar `amex/amex.mjs:89-91` |
| 30 november 2026 | Dennie | besluit | Het overzicht in de map op Drive ("Van mij wel") | commentaar `amex/amex.mjs:325-330` |
| 30 november 2026 | Dennie | besluit | Alle perioden op een rij met het saldo | commentaar `amex/amex.mjs:381-385` |
| 30 november 2026 | Dennie | besluit | Eerst vaste regels, dan AI voor de rest; op de grenzen "A" | commentaar `amex/amex.mjs:227-229`, `migraties/1329-amex-voorstel.sql:1-3` |
| 30 november 2026 | Dennie | besluit | Een hotel of Booking alleen via het betaalbewijs ("Bouw die check wel zo in") | commentaar `amex/amex.mjs:126-127`, `amex/amex.mjs:153` |
| 30 november 2026 | Dennie | gezegd | Bepaalde tegenpartijen waren van een collega met de kaart; uitzondering tot het vertrek van die collega | commentaar `amex/amex.mjs:19-24` (namen niet overgenomen) |
| 1 december 2026 | Dennie | besluit | Het overzicht vanzelf per mail aan de boekhouder, meteen aan ("Ja meteen aan") | commentaar `amex/fleurmail.mjs:1-4`, `migraties/1330-amex-fleur-mail.sql:11`, commentaar `server.mjs:2015-2016` |
| 1 december 2026 | Dennie | gevraagd | Voorstellen bij wat nog niet is ingedeeld en leren | commentaar `server.mjs:2017` |
| 1 december 2026 | Dennie | besluit | Indeling van Geld: hoofdscherm, verkoop, inkoop, AMEX en analyse als tabs | commentaar `sales/schermen.js:993-994` |
| 3 december 2026 | `[onbekend]` | waarneming | Een afschrijving zonder naam en IBAN was nooit in te delen; indelen mag, onthouden niet | commentaar `bank.mjs:311-312` |
| 19 december 2026 | `[onbekend]` | regel | Een mislukt voorstel is een fout van de taak (P1) | commentaar `server.mjs:2026` |
