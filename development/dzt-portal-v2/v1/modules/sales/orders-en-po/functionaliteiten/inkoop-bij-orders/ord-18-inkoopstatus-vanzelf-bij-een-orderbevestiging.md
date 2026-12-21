# ORD-18 Inkoopstatus vanzelf bij een orderbevestiging

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** komt er een orderbevestiging van een leverancier binnen met het offertenummer als `[OF-…]` in het onderwerp, dan gaan de passende inkoopregels van 1, 2 of 3 naar 4 (bevestigd). Een digitale regel (licentie, Care Plus, abonnement) gaat naar 5 (binnen).
- **Stand in v1:** schaduw: dezelfde beleidssleutel `orders.inkoopstatus`, beginwaarde `schaduw` (`migraties/1157-orders-inkoopstatus.sql:19`); de actieronde roept de functie alleen aan bij `schaduw` of `aan` (`mail/acties.mjs:338`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de actieronde van de mail.
- **Schermen:** geen eigen scherm; in Orders via ORD-19 en het signaal `bestelling_zonder_regel`.
- **Routes, functie of taak:** `bijBevestiging` (`orders/inkoopstatus.mjs:124-130`), aangeroepen in de actieronde van `mail/acties.mjs:337-342` bij een bericht met de herkenning `order` en reden `dossier`; de kern is `zetInkoopstatus` (`orders/inkoopstatus.mjs:56-111`).
- **Regels:**
  - De offerte: een offerte met nummer, niet afgewezen of vervallen, waarvan `[nummer]` in het onderwerp staat; precies één, anders `geen_offerte` (`orders/inkoopstatus.mjs:125-129`).
  - Is de offerte geen order (geen akkoord en geen PO), dan niets met code `geen_order` (`orders/inkoopstatus.mjs:125-126`, `orders/inkoopstatus.mjs:69`).
  - Het adres is de afzender van het bericht (`orders/inkoopstatus.mjs:129`).
  - Doel 5 in plaats van 4 als `isDigitaal` op titel, omschrijving of projectnaam een licentiewoord vindt zonder hardwarewoord (`orders/inkoopstatus.mjs:49-53`, `orders/inkoopstatus.mjs:74-78`).
  - Verder dezelfde regels als ORD-17 (keuze van de regel, alleen omhoog, nooit klaar, daglimiet, audit); de sleutel is `bevestigd:<gesprek>:<stap>`, dus één keer per gesprek en stap (`orders/inkoopstatus.mjs:14-15`, `orders/inkoopstatus.mjs:64-65`).
  - Een fout wordt geteld en gelogd met alleen een code (`mail/acties.mjs:340-341`).
- **Gegevens:** zoals ORD-17; leest ook `mail_messages` (voor de PO van de automaat).
- **Toets:** `orders/toets.mjs:600-778`; `isDigitaal` ook in `ontvangst/toets.mjs:29`.
- **Zekerheid:** `[gecontroleerd]`; hoe de mail de herkenning `order` met reden `dossier` zet, is niet gelezen (module Mail).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bijBevestiging`, `isDigitaal` | `orders/inkoopstatus.mjs:124`, `orders/inkoopstatus.mjs:49` |
| De aanroep in de actieronde | `mail/acties.mjs:338` |
