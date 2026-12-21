# SVC-24 Terugkerende tickets: de ronde

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur vanaf 07:00 maakt de ronde van elk actief sjabloon waarvan de vervaldag bereikt is één gewoon ticket.
- **Stand in v1:** schaduw: `werk.terugkerend` begint false en `werk.terugkerend.schaduw` true (`migraties/1122-werk-terugkerend.sql:27-30`); in de schaduw geeft de ronde alleen terug wat hij zou maken. Alleen na de overstap (`werk/terugkerend.mjs:20`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** geen; het scherm Beheer toont de stand (SVC-23).
- **Routes, functie of taak:** taak `werk-terugkerend`, elke `3600e3` ms, niet voor 07:00 (`server.mjs:2160-2165`); `terugkerendRonde` (`werk/terugkerend.mjs:19-50`).
- **Regels:** periode en vervaldag uit `teMaken`: de vervaldag is bereikt en ligt niet voor de dag dat het sjabloon er kwam; een gemiste periode wordt niet ingehaald (`werk/kern.mjs:444-451`). Een demo-klant krijgt geen tickets (`werk/terugkerend.mjs:25`). Idempotent: `bron_ref` `terugkerend:<sjabloon>:<periode>` (`werk/terugkerend.mjs:30-31`). Vlak voor het maken het sjabloon opnieuw gelezen en vergrendeld; een eigenaar die niet meer in het team zit, wordt Triage (`werk/terugkerend.mjs:36-38`). Met een Care-contract krijgt het ticket het project van dat contract (`werk/terugkerend.mjs:39`). Audit `werkitem.nieuw` met bron `terugkerend` (`werk/terugkerend.mjs:41`). Een fout bij één sjabloon stopt de rest niet (`werk/terugkerend.mjs:44-47`).
- **Gegevens:** leest `werk_terugkerend`, `klant`, `care_contract`; schrijft `werkitem`.
- **Toets:** `werk/toets-b.mjs` (schaduw, idempotent per periode).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `terugkerendRonde` | `werk/terugkerend.mjs:19` |
| `teMaken`, `periodeVan` | `werk/kern.mjs:448`, `werk/kern.mjs:438` |
| taak | `server.mjs:2160` |
