# VSL-05 Actiepunten als projecttaak

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stappen die het klantdossier uit de notitie van een Wispr-meeting haalde, worden projecttaken zonder fase in het project van de notitie, in dezelfde transactie als het verslag.
- **Stand in v1:** flag `verslag` (true), als deel van de verslagronde (`verslag/verslag.mjs:234`). `[gecontroleerd]`.
- **Wie:** het systeem op naam van de eigenaar (audit, `verslag/verslag.mjs:178`). Een taak komt op naam van de oppakker als precies één actief teamlid met `werk.gebruiken` of `werk.eigen` die voornaam heeft (`verslag/verslag.mjs:146-151`).
- **Schermen:** geen eigen scherm; de taken staan in het project (module `projecten`).
- **Routes, functie of taak:** `verslagEnTaken` (`verslag/verslag.mjs:163-181`), `teamlid` (`verslag/verslag.mjs:146-151`), binnen de taak `verslag`.
- **Regels:**
  - Alleen als de notitie een project heeft, het dossier de notitie zonder fout las (`ai_fout` leeg), het project in het portaal staat (`IN_PORTAAL`) en niet is afgerond (`verslag/verslag.mjs:164-166`, `werk/projecten.mjs:39`). Het project wordt daarvoor vastgezet (`FOR UPDATE`, `verslag/verslag.mjs:165`).
  - De taken komen uit `dossier_item` met `bron_notitie_id` van de notitie, soort `stap` en een stand die niet `nee` is, op volgorde van id (`verslag/verslag.mjs:167-168`).
  - Het nummer volgt op het hoogste nummer zonder fase; bij 999 stopt het (`verslag/verslag.mjs:169-171`).
  - Tekst hooguit 500 tekens; de uitleg wordt de omschrijving; bron `ai`; deadline uit de stap (`verslag/verslag.mjs:173-175`).
  - Een stap die met "Wachten op" begint, krijgt status `wacht` en niemand; de rest `todo` met de oppakker als die eenduidig is (`verslag/verslag.mjs:172`, `verslag/verslag.mjs:175`).
  - Nooit dubbel: `projectstap.dossier_item_id` is uniek en de invoer heeft `ON CONFLICT (dossier_item_id) DO NOTHING` (`migraties/1056-verslag.sql:22-23`, `verslag/verslag.mjs:174`).
  - Audit `projectstap.nieuw` per taak met bron `verslag`; bij minstens één taak gaat `project.row_version` omhoog (`verslag/verslag.mjs:178`, `verslag/verslag.mjs:180`).
  - Nee op de klantkaart haalt een taak weg zolang hij op `todo` of `wacht` staat en `row_version = 1` heeft (`notities.mjs:238-239`, module `notities`).
- **Gegevens:** leest `project`, `dossier_item`, `gebruiker`, `rol_permissie`; schrijft `projectstap`, `project`, `audit_event`.
- **Toets:** `verslag/toets.mjs:151` (Nee haalt de taak weg), `verslag/toets.mjs:160` (project buiten het portaal krijgt geen taken), `verslag/toets.mjs:146` (niets dubbel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verslagEnTaken` (de taken) | `verslag/verslag.mjs:163-181` |
| `teamlid` (ook gebruikt door het dossier) | `verslag/verslag.mjs:146`, `notitie-dossier.mjs:33` |
| `IN_PORTAAL` | `werk/projecten.mjs:39` |
