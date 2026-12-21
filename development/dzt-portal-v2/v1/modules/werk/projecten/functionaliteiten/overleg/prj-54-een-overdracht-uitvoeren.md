# PRJ-54 Een overdracht uitvoeren (de ronde)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (21 december 2026):** het bestand `werk/overleg.mjs` hoort sinds het besluit van Losseny van 21 december 2026 bij de module service; de beschrijving staat nu in [svc-64-een-overdracht-uitvoeren.md](../../../service/functionaliteiten/overleg/svc-64-een-overdracht-uitvoeren.md). De tekst hieronder is de beschrijving van voor de verplaatsing.

- **Wat:** elke vijf minuten voert een ronde elke overdracht uit waarvan de ingangstijd voorbij is en die niet uitgevoerd of gestopt is, ook als de server toen uit stond. Per stuk werk één regel; een tweede ronde draagt niets opnieuw over.
- **Stand in v1:** achter de vlaggen `werk.schrijver` (beginwaarde false, `migraties/1091-werk-schrijver.sql:6`) en `werk.overdracht` (beginwaarde true, `migraties/1168-service-los.sql:69`) (`werk/overleg.mjs:18`, `werk/overleg.mjs:90`).
- **Wie:** geen gebruiker; audit met actor `null` (`werk/overleg.mjs:117`).
- **Schermen:** geen scherm voor de ronde; het resultaat staat in `#overdracht` (PRJ-53).
- **Routes, functie of taak:** achtergrondtaak `werk-overdracht`, `5 * 60e3` (`server.mjs:2155-2159`); `overdrachtRonde` (`werk/overleg.mjs:89-134`).
- **Regels:**
  - Eén transactie per overdracht; een fout laat alles staan en de volgende ronde probeert opnieuw (`werk/overleg.mjs:93-131`).
  - Geschreven wordt alleen als de collega op dat moment nog eigenaar is en het werk nog open staat (`werk/overleg.mjs:104-110`). Wat al eens is overgedragen, wordt overgeslagen (`werk/overleg.mjs:99-102`).
  - Een projecttaak krijgt `nog_naar_notion`; de projectleider wordt `project.leider_id` (`werk/overleg.mjs:107-109`). Bij een ticket een gebeurtenis in `werkbericht` (`werk/overleg.mjs:114-115`). Elk geraakt project krijgt één keer een nieuwe `row_version` (`werk/overleg.mjs:121`).
  - Blijft er werk zonder ontvanger, dan is de overdracht niet klaar en krijgt de maker één inboxmelding met een vaste sleutel (`werk/overleg.mjs:122-125`).
  - In het log alleen ids, tellingen en codes (`server.mjs:2157`).
- **Gegevens:** schrijft `werkitem`, `projectstap`, `project`, `werk_terugkerend`, `werk_overdracht_regel`, `werk_overdracht`, `werkbericht`, `audit_event`; roept `inbox_meld` aan.
- **Toets:** `werk/toets-service.mjs:264` (met een testklok: voor de grens, op de grens, gemist, herhaald).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overdrachtRonde`, `OVERDRACHT_VLAG` | `werk/overleg.mjs:89`, `werk/overleg.mjs:18` |
| `elke('werk-overdracht', …)` | `server.mjs:2155` |
