# KTM-34 Dealacties: volgende stap en opvolgconcept

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na Ja zet het Kantoor bij een deal een volgende stap in DZT Sales of de vaste opvolgmail als concept in Gmail, via dezelfde route als het scherm Opvolgen.
- **Stand in v1:** aan; deals staan alleen op het bureau van sales met `cc.opvolgen` aan (beginwaarde false, `migraties/504-opvolgen.sql:17`; `kantoor/bronnen.mjs:97`). `[gecontroleerd]`
- **Wie:** voorgesteld door sales (`kantoor/kern.mjs:462-463`); Ja van de eigenaar.
- **Schermen:** het voorstel in het gesprek; bij het opvolgconcept een voorbeeld van onderwerp en tekst (`kantoor/kern.mjs:332-339`).
- **Routes, functie of taak:** keuring (`kantoor/kern.mjs:557-568`); `doeZelf` (`kantoor/motor.mjs:625-640`) roept `POST /api/opvolgen` in het proces aan (`opvolg`, `server.mjs:604`; module Kansen).
- **Regels:** alleen op een deal uit de context (`kantoor/kern.mjs:558-559`). De stap: tekst gekeurd door `keurActie` uit `opvolgen/kern.mjs`, datum vandaag tot `MAX_DEALSTAP` = 90 dagen vooruit, getallentoets (`kantoor/kern.mjs:562-567`, `kantoor/kern.mjs:620`). Het concept alleen als de deal een mailadres heeft, Gmail gekoppeld is en er vandaag nog geen was; het adres zelf komt nooit in het Kantoor (`kantoor/kern.mjs:332-339`, `kantoor/kern.mjs:561`). De opdracht-id is vast per voorstel, dus een tweede Ja schrijft niets opnieuw (`kantoor/motor.mjs:628-629`). Aanpassen: tekst en datum (`kantoor/kern.mjs:770-775`).
- **Gegevens:** via `POST /api/opvolgen` Notion, Gmail en `deal_opvolging` (niet gelezen).
- **Toets:** `kantoor/toets.mjs:803-850`.
- **Zekerheid:** `[gecontroleerd]` voor het Kantoor-deel.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `dealstap`/`dealconcept` in `keurEen` en `doeZelf`, deals op het bureau | `kantoor/kern.mjs:557`, `kantoor/motor.mjs:625`, `kantoor/kern.mjs:331` |
