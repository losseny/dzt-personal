# KLA-07 Inkoop per project op het profiel

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de kaart van een project de inkoopregels met orderstatus (1 offerte tot en met 5 binnen), leverancier, nummer, nodig-op en een signaal rood of oranje.
- **Stand in v1:** aan voor wie offertes mag lezen. Welke bron: met de flag `werk.schrijver` aan uit `werkitem` en `projectstap` (`leesInkoopWerk`), anders uit Linear (`leesInkoop`) (`klanten/routes.mjs:283`, `klanten/routes.mjs:298`, `werk/spiegel.mjs:22`). `[gecontroleerd]`.
- **Wie:** `offerte.lezen` (`klanten/routes.mjs:298`).
- **Schermen:** Command `#klant/<id>`, blok Inkoop bij een Notion-project of op de locatie (`app.js:8930-8931`, `app.js:9083`).
- **Routes, functie of taak:** onderdeel van `GET /api/klanten/:id` (`klanten/routes.mjs:296-298`, `klanten/routes.mjs:321-322`, `klanten/routes.mjs:329-330`, `klanten/routes.mjs:369`); functies in `klanten/inkoop.mjs`.
- **Regels:** uit Linear alleen issues met een label uit de groep `orderstatus`, niet geannuleerd, binnen alleen van de laatste 60 dagen (`klanten/inkoop.mjs:14`, `klanten/inkoop.mjs:59-63`); hooguit 5 pagina's van 100; meer geeft "niet gelezen", nooit stil afgekapt (`klanten/inkoop.mjs:70-79`); een lezing blijft 5 minuten, na een fout pas na een minuut opnieuw; ouder dan 30 minuten telt als niet gelezen (`klanten/inkoop.mjs:14`, `klanten/inkoop.mjs:89-94`); een issue hoort bij een project via de id van het Linear-project of via `project_id`, nooit op naam (`klanten/inkoop.mjs:20`, `klanten/inkoop.mjs:105-109`); uit de beschrijving alleen de eerste tabel `| Veld | Waarde |` (`klanten/inkoop.mjs:23-35`); rood bij nodig-op verstreken of besteld met 3 werkdagen zonder update, oranje bij nodig binnen 2 werkdagen (`klanten/inkoop.mjs:47-52`); volgorde open eerst, binnen achteraan (`klanten/inkoop.mjs:97-99`). Uit `werkitem` dezelfde vorm, zonder taken uit Linear (`klanten/inkoop.mjs:118-133`). Niet gelezen toont "geen verbinding met Linear", geen lege lijst (`app.js:8931`).
- **Gegevens:** leest `werkitem`, `werkbericht`, `werk_linear_project`, `projectstap`, `projectstap_opmerking`; extern Linear (`klanten/inkoop.mjs:71`).
- **Toets:** `klanten/toets.mjs:279`, `klanten/toets.mjs:354`, `klanten/toets.mjs:363`.
- **Zekerheid:** `[gecontroleerd]`. `klanten/inkoop.mjs` wordt ook door Orders, Ontvangst, Inkooporder en het scherm-kanaal gebruikt; zie [koppelingen](../../koppelingen.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesInkoop`, `leesInkoopWerk`, `inkoopVan`, `inkoopRegel` | `klanten/inkoop.mjs:89`, `klanten/inkoop.mjs:118`, `klanten/inkoop.mjs:105`, `klanten/inkoop.mjs:42` |
