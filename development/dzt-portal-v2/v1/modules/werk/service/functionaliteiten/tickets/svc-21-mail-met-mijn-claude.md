# SVC-21 Mail met mijn Claude

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop die de eigen Claude van de collega opent met een vraag waarin alleen de ticketsleutel staat; die Claude haalt het ticket via de DZT-koppeling (`ticket_mail_voorbereiden`) en zet een concept in zijn eigen Gmail. Het portaal schrijft niets in Gmail.
- **Stand in v1:** aan; alleen een link in het scherm (`werk/scherm.js:1232-1237`). `[gecontroleerd]`.
- **Wie:** het team; geen stagiair of partner; alleen bij een ticket met een klant (`werk/scherm.js:1233`).
- **Schermen:** onder het werklog in het detail (`werk/scherm.js:1060`).
- **Routes, functie of taak:** geen route in Service; een link naar `claude.ai/new?q=…` (`werk/scherm.js:1235`). De tool `ticket_mail_voorbereiden` staat in `urenmcp/mcp.mjs` (module Team-MCP).
- **Regels:** de vraag is een vaste zin met de sleutel, "Zet met de DZT-koppeling (ticket_mail_voorbereiden) een mailconcept klaar in mijn Gmail voor ticket <sleutel>. Doel van de mail: "; er gaat geen tekst van het ticket mee (`werk/scherm.js:1234`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; wat de tool doet is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mailMetClaude` | `werk/scherm.js:1232` |
