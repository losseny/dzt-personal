# KPO-08 Tickets: de lijst met de stand in de taal van de klant

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de tickets van de klant, open bovenaan en gesloten ingeklapt, met sleutel, titel, stand, datum geopend en gewijzigd en het aantal berichten.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#tickets` (`klantportaal/scherm.js:422-433`); ook op Overview (`klantportaal/scherm.js:271-272`).
- **Routes, functie of taak:** `GET /api/mijn`, deel tickets (`klantportaal/routes.mjs:257-265`); `ticketStand`, `ticketVoorKlant`, `titelVoorKlant` (`klantportaal/routes.mjs:56-62`, `:162-166`, `:175-180`).
- **Regels:** een ticket met `klant_ziet` uit bestaat in het portaal niet (`klantportaal/routes.mjs:256-258`). De stand: `klaar` = closed, `geannuleerd` = cancelled, `wacht` op de klant = waiting_for_you, ander wachten = waiting, `bezig` of `review` = in_progress, `triage` = new, de rest planned (`klantportaal/routes.mjs:56-62`). Waiting for you blijft alleen staan als het laatste portaalbericht van DZT is; dat bericht is dan de vraag (`klantportaal/routes.mjs:162-166`). De titel: `klant_titel` als die er is, anders de titel zonder voorvoegsels als `[..]`, `Re:`, `Fwd:`, waarschuwingswoorden en de klantnaam (`klantportaal/routes.mjs:174-180`, `klantportaal/routes.mjs:264`). Berichten: alleen soort `portaal` en niet intern; een collega van de klant met naam, iemand van DZT met voornaam en "(DZT)" (`klantportaal/routes.mjs:259-263`, `klantportaal/routes.mjs:36`). In `klantportaal/routes.mjs:172` staat een klantnaam als voorbeeld, namen niet overgenomen.
- **Gegevens:** leest `werkitem` (`klant_ziet`, `klant_titel`), `werkbericht`, `gebruiker`.
- **Toets:** `klantportaal/toets.mjs:21`, `klantportaal/toets.mjs:23`, `klantportaal/toets.mjs:34`, `klantportaal/toets.mjs:178`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketStand`, `ticketVoorKlant`, `titelVoorKlant`, `VOORVOEGSELS` | `klantportaal/routes.mjs:56`, `:162`, `:175`, `:174` |
| `tickets`, `TICKET` | `klantportaal/scherm.js:422`, `klantportaal/scherm.js:23` |
