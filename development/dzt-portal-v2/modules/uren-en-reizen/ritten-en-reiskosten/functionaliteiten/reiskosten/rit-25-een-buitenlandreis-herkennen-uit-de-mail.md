# RIT-25 Een buitenlandreis herkennen uit de mail

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een automaat leest binnengekomen mail van Booking.com (betaalbewijs) en KLM of Transavia (boekingsbevestiging) en legt elke boeking buiten Nederland vast: hotel of vlucht, data, plaats, naam, nummer en bedrag. Een geannuleerde Booking-reservering telt niet. Geen AI.
- **Stand in v1:** achter het beleid `reiskosten.buitenland` in `mail_actie_beleid`, beginwaarde `schaduw` (`migraties/1270-reiskosten-buitenland.sql:56`). Herkennen loopt in `schaduw` en `aan`; bij `uit` of een andere waarde gebeurt niets (`reiskosten.mjs:76-77`). De stand in productie is `[onbekend]`.
- **Wie:** geen gebruiker; de taak `reiskosten` (zie [achtergrondtaken](../../achtergrondtaken.md)). De boeking hoort bij de gebruiker van de eerste redacteur van de mailbox (`reiskosten.mjs:84-85`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `reiskostenRonde` stap 1 (`reiskosten.mjs:81-100`); de lezers `leesBooking`, `leesVlucht`, `datumUit`, `bedragUit` (`reiskosten.mjs:27-69`); de taak `elke('reiskosten', 30 * 60e3)` (`server.mjs:1926-1935`).
- **Regels:**
  - Bronnen: afzender en onderwerp vast in `BRONNEN` (`reiskosten.mjs:71-72`); alleen inkomende mail van de laatste 120 dagen die nog geen boeking is (`reiskosten.mjs:81-87`).
  - Booking: naam, inchecken, uitchecken en een adresregel "plaats, land" zijn nodig, uitchecken niet voor inchecken; bedrag na "Bedrag betaald" (`reiskosten.mjs:48-55`).
  - Vlucht: minstens één Vluchtdatum en een regel "(XXX) → plaats (YYY)"; het bedrag na Totaal; Amex als er "American Express" na Totaal staat; passagiers geteld aan "Seat:" (`reiskosten.mjs:58-69`).
  - Datums als "19 november 2026" of "09 nov 2026" in Nederlandse of Engelse maandafkortingen (`reiskosten.mjs:21`, `reiskosten.mjs:27-31`). Bedragen in euro worden centen; een andere munt blijft tekst (`reiskosten.mjs:33-43`).
  - Nederland: een hotel met land Netherlands, Nederland of The Netherlands; een vlucht tussen twee Nederlandse velden uit een vaste lijst telt als Nederland (`reiskosten.mjs:22-23`, `reiskosten.mjs:68`, `reiskosten.mjs:91`).
  - Plaats tot 120 en naam tot 200 tekens; een bestaande bron wordt niet opnieuw ingevoegd (`reiskosten.mjs:92-95`).
  - Annulering: een mail van Booking.com in 120 dagen met geannuleerd of cancel in het onderwerp en het boekingsnummer (6 tot 14 cijfers) in de tekst (`reiskosten.mjs:98-100`).
  - Geen mailinhoud in de tabel; in het log alleen tellingen en codes (`migraties/1270-reiskosten-buitenland.sql:30`, `server.mjs:1933`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mailbox_grants`, `app_users`, `mail_actie_beleid`; schrijft `reis_boeking`.
- **Toets:** `reiskosten-toets.mjs:10-25` (de lezers); `reiskosten-toets.mjs:47-61` (schaduw, Nederland, annulering, een tweede ronde leest niets opnieuw).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reiskostenRonde`, `BRONNEN`, `leesBooking`, `leesVlucht`, `datumUit`, `bedragUit` | `reiskosten.mjs:75`, `reiskosten.mjs:71`, `reiskosten.mjs:48`, `reiskosten.mjs:58`, `reiskosten.mjs:27`, `reiskosten.mjs:33` |
