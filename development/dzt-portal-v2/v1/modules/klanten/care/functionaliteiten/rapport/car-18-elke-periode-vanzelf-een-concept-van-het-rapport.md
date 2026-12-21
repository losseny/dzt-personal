# CAR-18 Elke periode vanzelf een concept van het rapport

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur vanaf 07:00 maakt een ronde per lopend contract één concept van het Care-rapport over de vorige maand of het vorige kwartaal (wat het contract kiest), met de gegevens uit de database, de tekst van het vorige rapport als basis en een ticket voor de vaste techneut om het na te lopen.
- **Stand in v1:** achter de flag `care.rapport`, beginwaarde true (`migraties/1221-care-rapport.sql:41-43`); het ticket alleen met `werk.schrijver` aan (`care/rapport.mjs:395`, `care/rapport.mjs:412`). `[gecontroleerd]`; de stand in productie is `[onbekend]`.
- **Wie:** de ronde; het rapport krijgt geen maker (`gemaakt_door` leeg, `migraties/1221-care-rapport.sql:30`).
- **Schermen:** geen; het concept staat daarna in `/carerapport` (CAR-30) en op de klantkaart (CAR-21).
- **Routes, functie of taak:** de taak `care-rapport`, `3600e3` (`server.mjs:2186-2191`); `careRapportRonde` (`care/rapport.mjs:410-429`), `maakRapport` (`care/rapport.mjs:386-404`), `basisInhoud` (`care/rapport.mjs:213-233`).
- **Regels:** vóór 07:00 niets (`server.mjs:2187`). Voor maand en kwartaal apart: alleen in de eerste 30 dagen na het begin van de nieuwe periode (`INHAAL_DAGEN`, `care/rapport.mjs:33`, `care/rapport.mjs:413-415`). Contracten: geen democlant, `rapport_maanden` gelijk aan die lengte, gestart vóór het einde van de periode, niet geëindigd vóór het begin, nog geen rapport voor die periode (`care/rapport.mjs:416-417`). Elk contract in een eigen transactie; een fout geeft alleen de code (`care/rapport.mjs:419-427`). Een bestaand rapport wordt teruggegeven, niet opnieuw gemaakt; uniek per contract en periode (`care/rapport.mjs:388-389`, `migraties/1221-care-rapport.sql:34`). Het nieuwe concept neemt de aanspreekvorm, de omgeving, de statuslijst en de techneut van het vorige rapport over als het contract ze niet heeft (`care/rapport.mjs:214-215`, `care/rapport.mjs:218`, `care/rapport.mjs:228`). Het nummer is `DZT-CARE-<contract>-<jaar>M<maand>` of `...Q<n>` (`care/rapport.mjs:217`). De vier cijfers: uren, opgeloste meldingen, storingen gezien door Neryx en "Niets" van de klant nodig (`care/rapport.mjs:220-223`). De werkpunten: een vaste onderhoudsregel plus hooguit zes open meldingen (`care/rapport.mjs:170`, `care/rapport.mjs:229-230`). Het ticket: prioriteit 3, aan de techneut of aan niemand, deadline over 7 dagen, bron `care` met `carerapport:<contract>:<periode>`, een checklist en de link `/carerapport#<id>` (`care/rapport.mjs:396-398`); de tekst noemt de eigenaar bij naam (namen niet overgenomen). Audit `care.rapport_nieuw` (`care/rapport.mjs:402`). De tekst begint op `wacht` (`migraties/1221-care-rapport.sql:22`) en gaat naar CAR-20.
- **Gegevens:** schrijft `care_rapport`, `werkitem` (via `maakTicket`), `audit_event`; leest `care_contract`, `klant`, `gebruiker` en de gegevens van CAR-19.
- **Toets:** `care/toets-rapport.mjs:103` (democlant, contract dat net begon), `care/toets-rapport.mjs:113`, `care/toets-rapport.mjs:263` (per maand).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De taak `care-rapport`, `careRapportRonde`, `maakRapport`, `basisInhoud`, `CONTRACT` | `server.mjs:2186`, `care/rapport.mjs:410`, `care/rapport.mjs:386`, `care/rapport.mjs:213`, `care/rapport.mjs:381` |
| Periodes | `care/rapport.mjs:39-52` |
