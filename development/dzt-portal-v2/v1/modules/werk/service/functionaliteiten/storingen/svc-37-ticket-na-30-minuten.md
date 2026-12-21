# SVC-37 Ticket na 30 minuten

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een apparaat dat 30 minuten of langer gemeld blijft, krijgt één ticket in Triage met de geschiedenis erin. Een systeemmelding krijgt meteen een ticket.
- **Stand in v1:** achter de flag `werk.storing.ticket`, beginwaarde true (`migraties/1135-storingen.sql:41`). Draait in de spiegelronde zodra het portaal schrijft (`werk/spiegel.mjs:343`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen; het ticket staat in Tickets.
- **Routes, functie of taak:** `ticketRonde` (`werk/storing.mjs:231-259`), aangeroepen uit `spiegelRonde` (`werk/spiegel.mjs:343`), taak `werk-spiegel` elke 15 minuten (`server.mjs:2059`).
- **Regels:** eerst `leerVanTickets` (SVC-36), ook met de flag uit (`werk/storing.mjs:232-233`). Kandidaat: een reeks met de laatste melding binnen 24 uur, zonder ticket, waarvan de eerste en laatste melding 30 minuten of meer uit elkaar liggen, of met een systeemmelding (`werk/storing.mjs:234-239`). "Weer online" staat niet in de mail (`werk/storing.mjs:11-12`). Hooguit 20 per ronde (`werk/storing.mjs:238`). Titel en tekst alleen uit de meldingen en de gekoppelde hardware, de laatste 50 meldingen (`werk/storing.mjs:190-211`). Prioriteit 2, bron `storing`, `bron_ref` apparaat plus begin van de reeks, dus één ticket per reeks (`werk/storing.mjs:247-248`). Een fout bij één apparaat stopt de rest niet; in het log alleen id en code (`werk/storing.mjs:252-256`).
- **Gegevens:** leest `apparaat`, `apparaat_melding`, `projectdoc`; schrijft `werkitem`, `apparaat` (`ticket_id`).
- **Toets:** `werk/toets-storing.mjs` (de regel van 30 minuten).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketRonde`, `DREMPEL_MIN` | `werk/storing.mjs:231`, `werk/storing.mjs:26` |
| `ticketTitel`, `ticketTekst` | `werk/storing.mjs:190`, `werk/storing.mjs:202` |
