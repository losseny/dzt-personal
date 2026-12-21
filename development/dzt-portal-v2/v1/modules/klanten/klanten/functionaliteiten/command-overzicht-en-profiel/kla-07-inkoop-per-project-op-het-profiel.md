# KLA-07 Inkoop per project op het profiel

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (deel, 21 december 2026):** het bestand `klanten/inkoop.mjs` hoort sinds het besluit van Losseny van 21 december 2026 bij de module orders-en-po; wat het bestand zelf doet (de lezing uit Linear en uit `werkitem`, de tabel Veld en Waarde, de signalen en de volgorde), staat nu in [ORD-04](../../../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md). Hier blijft alleen het blok Inkoop op het klantprofiel. Het oude deel is weggehaald (besluit Losseny, 21 december 2026: *"alles klopt"*).

- **Wat:** op de kaart van een project de inkoopregels met orderstatus (1 offerte tot en met 5 binnen), leverancier, nummer, nodig-op en een signaal rood of oranje.
- **Stand in v1:** aan voor wie offertes mag lezen. Welke bron: met de flag `werk.schrijver` aan uit `werkitem` en `projectstap` (`leesInkoopWerk`), anders uit Linear (`leesInkoop`) (`klanten/routes.mjs:283`, `klanten/routes.mjs:298`, `werk/spiegel.mjs:22`). `[gecontroleerd]`.
- **Wie:** `offerte.lezen` (`klanten/routes.mjs:298`).
- **Schermen:** Command `#klant/<id>`, blok Inkoop bij een Notion-project of op de locatie (`app.js:8930-8931`, `app.js:9083`).
- **Routes, functie of taak:** onderdeel van `GET /api/klanten/:id` (`klanten/routes.mjs:296-298`, `klanten/routes.mjs:321-322`, `klanten/routes.mjs:329-330`, `klanten/routes.mjs:369`); de functies `leesInkoop`, `leesInkoopWerk` en `inkoopVan` uit `klanten/inkoop.mjs` (`klanten/routes.mjs:26`; module orders-en-po, zie [ORD-04](../../../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md)).
- **Regels:** de regels van de lezing, de signalen en de volgorde staan in [ORD-04](../../../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md). Op het profiel: niet gelezen toont "geen verbinding met Linear", geen lege lijst (`app.js:8931`).
- **Gegevens:** via `klanten/inkoop.mjs` `werkitem`, `werkbericht`, `werk_linear_project`, `projectstap`, `projectstap_opmerking` of Linear (zie [ORD-04](../../../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md)).
- **Toets:** `klanten/toets.mjs:279`, `klanten/toets.mjs:354`, `klanten/toets.mjs:363`.
- **Zekerheid:** `[gecontroleerd]`. `klanten/inkoop.mjs` wordt ook door Orders, Ontvangst, Inkooporder en het scherm-kanaal gebruikt; zie [koppelingen](../../koppelingen.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De aanroep van `leesInkoop`, `leesInkoopWerk` en `inkoopVan` | `klanten/routes.mjs:298`, `klanten/routes.mjs:322`, `klanten/routes.mjs:330` |
