# ORD-25 De bestelling bij de distributeur als voorstel

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** past er een inkoopquote, dan zet de regel een bestelmail aan de distributeur klaar als voorstel in de concepten van Command, met de quote als bijlage-verwijzing. Pas de klik van de eigenaar op Zet in Gmail zet hem in Gmail; versturen is zijn knop.
- **Stand in v1:** alleen als beleid `po` op `aan` staat (beginwaarde `schaduw`) (`po/po.mjs:295`, `migraties/1136-po.sql:31`). `[gecontroleerd]`.
- **Wie:** geen gebruiker bij het maken; de eigenaar bij Zet in Gmail (module Mail).
- **Schermen:** geen scherm in deze module; het voorstel staat in de concepten (module Mail).
- **Routes, functie of taak:** `eenPo` stap 5 (`po/po.mjs:329-343`); `bestelling` (`po/po.mjs:34`); `bestelTekst` (`po/po.mjs:176-184`).
- **Regels:**
  - Alleen met een gekozen quote en als de server de conceptenlaag meegeeft (`po/po.mjs:330`, `server.mjs:1959`).
  - Het concept staat in de mailbox van de eigenaar waar hij editor is (`po/po.mjs:331-333`).
  - Aan het vaste besteladres, in cc het aanspreekpunt van de distributeur uit `LEVERANCIERS` (`po/po.mjs:32-34`, adressen niet overgenomen).
  - De tekst noemt alleen de quote (nummer, datum, regels, totaal netto); nooit de PO, de verkoopprijs of de eindklant. Is de quote ouder dan 30 dagen, dan de vraag of de prijs nog geldt (`po/po.mjs:175-184`).
  - Idempotent op de sleutel `po-bestelvoorstel-<id>` en `…-tekst` (`po/po.mjs:334-338`).
  - Het concept krijgt `bron = 'ai'`, `voorstel = 'po'` en de bijlage als verwijzing (Gmail-bericht en bestandsnaam); de PDF zelf wordt niet bewaard (`po/po.mjs:339`, `migraties/1136-po.sql:33-37`).
  - Het concept-id gaat in `po_order.draft_id` (`po/po.mjs:340-341`); daarop haakt ORD-17 in.
  - Het agent-account mag een voorstel niet naar Gmail zetten (`mail/routes.mjs:861`).
- **Gegevens:** leest `app_users`, `mailbox_grants`, `mailboxes`; schrijft `mail_drafts` (via de conceptenlaag), `po_order`.
- **Toets:** `po/toets.mjs:90-102`.
- **Zekerheid:** `[gecontroleerd]`; de conceptenlaag (`concepten.maak`, `concepten.bewaar`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bestelTekst`, `bestelling`, stap 5 | `po/po.mjs:176`, `po/po.mjs:34`, `po/po.mjs:330` |
