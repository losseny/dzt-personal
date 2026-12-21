# KNS-15 Een kans aanmaken

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuwe kans bij een klant, met naam en fase en zo nodig waarde en project.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar (`cc.eigenaar` en het adres van de eigenaar) altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.lezen` (lezen) of `deal.schrijven` (schrijven); nooit het agent-account (`salesdb/kansen.mjs:255-260`).
- **Schermen:** DZT Sales › klantdossier, formulier Nieuwe kans (`salesapp/salesapp.js:645-655`); de kaart in Werk linkt ernaar (`werk/scherm.js:732`). Ook de MCP-tool `ticket_naar_sales` maakt een kans via deze route (`urenmcp/mcp.mjs:601-602`).
- **Routes, functie of taak:** `POST /api/kansen` (`salesdb/kansen.mjs:307-311`); `maakKans` (`salesdb/kansen.mjs:196-212`).
- **Regels:** `naam` en `klant_id` zijn nodig (`salesdb/kansen.mjs:147-150`); onbekende velden zijn een fout (`salesdb/kansen.mjs:143-144`); de velden worden gekeurd volgens `VELDEN` (KNS-16). Fase standaard Lead (`salesdb/kansen.mjs:198`). Een project moet bij de klant of de partner horen (`salesdb/kansen.mjs:156-161`). `bron = 'portaal'` en `dzt_bewerkt = now()` (`salesdb/kansen.mjs:203`). Een bestaand documentnummer geeft 409; partner gelijk aan klant 400 (`salesdb/kansen.mjs:205-206`, `migraties/1166-saleskansen.sql:34`, `migraties/1167-saleskans-partner.sql:4`). Historie `aangemaakt` met de velden, audit `deal.aangemaakt` zonder velden (`salesdb/kansen.mjs:209-210`). Na aanmaken opent de schil de nieuwe kans (`salesapp/salesapp.js:654`).
- **Gegevens:** schrijft `deal`, `deal_historie`, `audit_event`; leest `klant`, `gebruiker`, `project`.
- **Toets:** `salesdb/toets-kansen.mjs:41` (B: zonder project en waarde).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/kansen'`, `maakKans`, `keur`, `keurProject` | `salesdb/kansen.mjs:307`, `salesdb/kansen.mjs:196`, `salesdb/kansen.mjs:141`, `salesdb/kansen.mjs:156` |
| `klantDossierBlok` (formulier) | `salesapp/salesapp.js:647` |
