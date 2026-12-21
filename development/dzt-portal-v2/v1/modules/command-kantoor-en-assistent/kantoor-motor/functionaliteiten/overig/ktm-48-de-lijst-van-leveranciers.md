# KTM-48 De lijst van leveranciers

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de levende lijst van leveranciers met een actief contact voor prijsaanvragen, met de cc's, de merken en de bron van het adres. Prijsaanvragen, inkoop, orders, PO's en de huisstijl gebruiken hem.
- **Stand in v1:** aan. De lijst wordt bij de start van de server uit de tabellen geladen (`server.mjs:1709`) en na een wijziging (`producten.mjs:413`, `producten.mjs:440`); tot dan geldt een vaste lijst in de code met namen en adressen van leveranciers (namen niet overgenomen, `kantoor/leveranciers.mjs:12-18`). `[gecontroleerd]`
- **Wie:** het systeem; beheren doet de eigenaar onder Producten › Leveranciers (`kantoor/leveranciers.mjs:6-7`; module Offertes of inkoop).
- **Schermen:** geen in deze module.
- **Routes, functie of taak:** `LEVERANCIERS` en `laadLeveranciers` (`kantoor/leveranciers.mjs:12-29`).
- **Regels:** alleen actieve leveranciers met een actief contact `aan` voor prijsaanvragen; cc's uit de contacten met `cc` (`kantoor/leveranciers.mjs:22-25`). `bron` alleen bij een adres van een contactpagina (`kantoor/leveranciers.mjs:8-9`, `kantoor/leveranciers.mjs:27`). De lijst wordt in plaats vervangen, zodat wie hem importeerde de nieuwe stand ziet (`kantoor/leveranciers.mjs:20`, `kantoor/leveranciers.mjs:26`).
- **Gegevens:** leest `leverancier`, `leverancier_contact` (`migraties/1587-leveranciers.sql`).
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. Hoort volgens deze beschrijving bij een andere module (zie de melding in het hoofdbestand).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LEVERANCIERS`, `laadLeveranciers` | `kantoor/leveranciers.mjs:12`, `kantoor/leveranciers.mjs:21` |
