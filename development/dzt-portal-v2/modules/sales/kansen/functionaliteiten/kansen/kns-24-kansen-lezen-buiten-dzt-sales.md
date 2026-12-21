# KNS-24 Kansen lezen buiten DZT Sales: het portaal en Werk

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie geen eigenaar is maar `deal.lezen` heeft, leest de kansen op het portaal in een lijst per fase, zonder knoppen. In Werk staat op de klantkaart en de projectpagina een kaart Kansen met links naar DZT Sales.
- **Stand in v1:** op het portaal achter de flag `sales.eigen_pipeline` (false): het menu-item verschijnt alleen als `/api/ik` `kansen` geeft (`server.mjs:666`, `dzt-schil.js:677`). In Werk: aan, maar de kaart verschijnt alleen als de route antwoordt (`werk/scherm.js:723-724`). `[gecontroleerd]`.
- **Wie:** portaal: geen eigenaar, niet de agent, `deal.lezen` en de flag (`server.mjs:314-315`, `server.mjs:666`); alleen `GET /api/kansen` en `GET /api/kansen/:id` (`server.mjs:314`). Werk: wie de route mag lezen, nooit een partner (`werk/scherm.js:722`).
- **Schermen:** portaal `/#kansen` (`portaal/portaal.js:2579-2591`, `portaal/portaal.js:2797`); Werk klantkaart en projectpagina, kaart Kansen (`werk/scherm.js:715-733`).
- **Routes, functie of taak:** `GET /api/kansen` (KNS-13).
- **Regels:** op het portaal komen deze routes alleen door het slot via `portaalLeesMag` (`server.mjs:1550`). De lijst op het portaal groepeert per fase, Negotiation eerst (`portaal/portaal.js:2578`, `portaal/portaal.js:2588`). De kaart in Werk toont open kansen eerst, met fase, volgende actie en waarde; bij `schrijven` staat er een link "Kans aanmaken of koppelen in Sales" (`werk/scherm.js:725-732`).
- **Gegevens:** zie KNS-13.
- **Toets:** `salesapp/toets.mjs:201` (kansen lezen op het portaal).
- **Zekerheid:** `[gecontroleerd]`. De schermen staan in bestanden van andere modules (`portaal/portaal.js`, `werk/scherm.js`); hier alleen het deel dat deze route gebruikt.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kansenLezen` | `portaal/portaal.js:2579` |
| `kansenKaart` | `werk/scherm.js:721` |
| `PORTAAL_LEES_ROUTES`, `portaalLeesMag` | `server.mjs:314`, `server.mjs:315` |
