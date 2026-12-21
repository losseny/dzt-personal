# PUI-50 De Care-melding van Milestone

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de Milestone-mail "Care Services expiring soon" wordt geen ticket meer maar vult de einddatum in de licentielijst; een afwijkende datum wordt een belletje voor de eigenaar.
- **Stand in v1:** aan; herkend in de supportintake en in de brug uit Linear (`werk/support.mjs:181`, `werk/support.mjs:216`, `werk/spiegel.mjs:300-301`). `[gecontroleerd]` voor de functies in deze module.
- **Wie:** geen gebruiker.
- **Schermen:** in de intake van Service als ruis met de merker `care_melding` (`werk/scherm.js:567`); de bron Care-melding Milestone in het overzicht (`sales/sales.js:105`).
- **Routes, functie of taak:** `careMeldingUit` (`licentie/licentie.mjs:431-444`), `careMeldingVastleggen` (`licentie/licentie.mjs:451-483`).
- **Regels:**
  - Herkend als het onderwerp precies die zin is (met of zonder het voorvoegsel van de supportgroep; een Re: of Fw: niet), de tekst Care Plus, Serial Number en Expiry Date noemt en een afzender er is van `milestonesys.com` (`licentie/licentie.mjs:431-437`).
  - Per regel SLC en einddatum uit de tekst; een ongeldige datum valt weg (`licentie/licentie.mjs:438-443`).
  - Eén keer per mail via `licentie_bericht` met de sleutel van de aanroeper (`support:<id>` of `linear:<issue>`) (`licentie/licentie.mjs:452`, `werk/support.mjs:216`, `werk/spiegel.mjs:301`).
  - Per SLC vergrendeld: onbekend wordt een rij zonder klant (bron `melding`, koppeling `vraag`); zonder einddatum alleen `care_tot` invullen; dezelfde datum niets; een andere datum wordt nooit overschreven maar een belletje voor de eigenaar (`licentie/licentie.mjs:454-481`).
  - Audit `licentie.care_melding` met alleen ids (`licentie/licentie.mjs:462`, `licentie/licentie.mjs:467`).
- **Gegevens:** schrijft `licentie`, `licentie_bericht`, `inbox`.
- **Toets:** `licentie/toets.mjs:78-89`, `licentie/toets.mjs:220`.
- **Zekerheid:** `[gecontroleerd]`; de intake zelf hoort bij Service.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `careMeldingUit`, `careMeldingVastleggen`, `CARE_ONDERWERP` | `licentie/licentie.mjs:433`, `licentie/licentie.mjs:451`, `licentie/licentie.mjs:431` |
