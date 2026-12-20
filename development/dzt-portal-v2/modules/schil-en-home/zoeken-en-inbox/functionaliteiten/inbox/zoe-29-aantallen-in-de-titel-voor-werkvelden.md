# ZOE-29 Aantallen in de titel van de pagina voor DZT Werkvelden

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** opent het programma DZT Werkvelden een verborgen venster van het portaal, dan zet het script de aantallen ongelezen meldingen en ongelezen mail vooraan de titel van de pagina. Werkvelden leest die titel en toont de aantallen op zijn logo (`inbox/inbox.js:410-414`).
- **Stand in v1:** aan voor een venster dat met `?werkvelden` is geopend.
- **Wie:** wie dat venster opent.
- **Schermen:** geen zichtbaar scherm; de titel van de pagina. Met `?berichten` opent het venster van het belletje meteen bij het laden (`inbox/inbox.js:425`).
- **Routes, functie of taak:** het blok in `inbox/inbox.js:415-426`; leest `GET /api/inbox` en de routes van [ZOE-25](zoe-25-chat-en-e-mail-in-het-venster.md).
- **Regels:**
  - Met `?werkvelden` in het adres zet het script `window.name` op `dzt-werkvelden`; daarna geldt de stand zolang het venster die naam houdt (`inbox/inbox.js:416-417`).
  - De titel krijgt de vorm `[meldingen|mail] ` voor de bestaande titel; er komt nooit inhoud in de titel (`inbox/inbox.js:412-413`, `inbox/inbox.js:419-420`).
  - In deze stand haalt elke verversing ook chat en mail op (`inbox/inbox.js:421`).
  - Zet een module haar eigen titel, dan zet het script de aantallen er meteen weer voor (`inbox/inbox.js:423-424`).
  - In deze stand ververst de pagina ook als ze niet zichtbaar is (`inbox/inbox.js:428`).
- **Gegevens:** `window.name` van het venster; geen andere opslag (`inbox/inbox.js:411-412`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor dit bestand. Het programma DZT Werkvelden zelf staat niet in de bronnen van deze module `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Herkennen van `?werkvelden` | `inbox/inbox.js:415-417` |
| `titel` | `inbox/inbox.js:420` |
| Openen met `?berichten` | `inbox/inbox.js:425` |
