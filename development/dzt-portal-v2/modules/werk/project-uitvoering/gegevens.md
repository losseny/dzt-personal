# Project-uitvoering: gegevens

**Module:** [Project-uitvoering](project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `voortgang_bron` | Per project de sheet (`drive_id`, `blad`), ontvanger, taal, `dagstatus`, `gelezen_op`, `fout` (alleen een code), `laatste_status` | `migraties/1316-voortgang.sql:20`; `drive_id` en `blad` mogen leeg samen (`migraties/1430-klantstand-en-zicht.sql:6-7`) | `voortgang/routes.mjs` |
| `voortgang_rij` | De items uit de sheet: sleutel, groep, naam, stand, diagnose, actie, onderdelen, notitie (intern), `in_bron` | `migraties/1316-voortgang.sql:5` | `voortgang/routes.mjs`; gelezen via `rijenVan` door `klantportaal/routes.mjs` |
| `scope_product` | Product Master en Baseline per project, met verkoop- en kostprijzen in centen | `migraties/1328-scope-levering.sql:7` | `scope/scope.mjs` (prijzen alleen geschreven, nooit gelezen door de route) |
| `scope_wijziging` | Change Register: delta, delta spares, prijs, status, akkoord door | `migraties/1328-scope-levering.sql:25` | `scope/scope.mjs` |
| `scope_levering` | Delivery & Logistics: leverancier, verzonden, voorraad, besteld open, gewicht in gram | `migraties/1328-scope-levering.sql:45` | `scope/scope.mjs` |
| `scope_import` | Wanneer en uit welk bestand de scope kwam | `migraties/1328-scope-levering.sql:59` | `scope/scope.mjs` |
| `oplevering` | Per project de schakelaar `aan`, de algemene opmerking, de vastlegging (tijd, naam, namens, handtekening als PNG, opgeleverd door, `snapshot`, `document_id`) | `migraties/1229-oplevering.sql:11`; samenhang aangepast in `migraties/1289-oplevering-zonder-handtekening.sql:5-7` | `oplevering/oplevering.mjs`, `oplevering/akkoord.mjs`, `scripts/oplevering.mjs`; gelezen door `werk/projecten.mjs:422` |
| `oplevering_punt` | Per punt de uitkomst, opmerking, `mee` en voor een eigen punt titel en groep | `migraties/1229-oplevering.sql:27` | `oplevering/oplevering.mjs` |
| `oplevering_uitnodiging` | Uitnodiging voor het online akkoord: klant namens wie, afronding, adres, sha256 van token en sessie, verloopt, ingetrokken | `migraties/1290-oplevering-akkoord.sql:10` | `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs:400` |
| `oplevering_akkoordcode` | Code als sha256, verloopt, pogingen (0 tot 5), gebruikt | `migraties/1290-oplevering-akkoord.sql:26` | `oplevering/akkoord.mjs` |
| `oplevering_mail` | Per mail van het akkoord: soort, stand, reden | `migraties/1290-oplevering-akkoord.sql:36` | `oplevering/akkoord.mjs` |
| `oplevering_akkoord` | Het akkoord: naam, adres, IP, user-agent, tijd; onveranderlijk door een trigger; één per afronding | `migraties/1290-oplevering-akkoord.sql:45`, trigger `:60-62` | `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs:296` |
| `pakbon` | Nummer, project, klant, datum, afleveradres, opmerking, regels (JSON), document, getekend document, taal | `migraties/1301-pakbon.sql:5`; `migraties/1313-pakbon-getekend.sql:5-6`; `migraties/1337-pakbon-taal.sql:3` | `pakbon/pakbon.mjs`; gelezen door `regels/` |
| `ontvangst` | Per inkoopregel of los pakket: stand (`schaduw`, `onderweg`, `binnen`, `weg`), titel, leverancier, vervoerder, verwacht, `van_status`, binnen op en door, foto, opmerking, `gemeld` | `migraties/1260-ontvangst.sql:6`; binnen zonder foto `migraties/1261-ontvangst-digitaal.sql:7-13`; foto hooguit 4000000 bytes `migraties/1352-verbeterpunten-migraties-3.sql:9` | `ontvangst/ontvangst.mjs` |
| `licentie` | Per SLC en bron: product, aantal, Care van en tot, licentiehouder, klant, project, koppeling, kandidaten, `actueel`, bron (`agreement`, `quote`, `hand`, `melding`) | `migraties/1331-project-auto.sql:33`; `migraties/1470-licenties-overzicht.sql:7-10`; `migraties/1490-licentie-addon-slc.sql:4-5`; `migraties/1500-licentie-care-melding.sql:4-5` | `licentie/licentie.mjs`, `scripts/licentie-import.mjs`; volgens de inventaris ook `klanten/team.mjs`, `werk/projectauto.mjs` |
| `licentie_bericht` | Welke berichten de ronde al las, met een code | `migraties/1331-project-auto.sql:56` | `licentie/licentie.mjs` |
| `licentie_herinnering` | Welke herinnering per SLC, einddatum en drempel al gegeven is | `migraties/1470-licenties-overzicht.sql:12` | `licentie/licentie.mjs` |
| `licentie_mail` | Welke afloopmail per SLC, einddatum en drempel met welke stand | `migraties/1495-licentie-mail.sql:4` | `licentie/licentie.mjs` |

## Gedeelde tabellen die deze module schrijft of leest

| Tabel | Wat de module ermee doet | Vindplaats |
|---|---|---|
| `klant_document` | Schrijft de status-PDF (bron `voortgang`), het opleverrapport (bron `oplevering`) en de pakbon en de getekende pakbon (bron `pakbon`); de toegestane bronnen zijn per migratie uitgebreid; deze bronnen krijgen zicht `openbaar` | `voortgang/routes.mjs:121`, `oplevering/oplevering.mjs:258`, `oplevering/akkoord.mjs:210`, `pakbon/pakbon.mjs:137`, `pakbon/pakbon.mjs:157`; `migraties/1229-oplevering.sql:43-44`, `migraties/1301-pakbon.sql:21-22`, `migraties/1316-voortgang.sql:36-37`, `migraties/1430-klantstand-en-zicht.sql:12-18` |
| `mail_drafts` | Schrijft het mailvoorstel `voortgang` en `oplevering` via `mail/concepten.mjs` en zet `bron` en `voorstel` | `voortgang/routes.mjs:131-138`, `oplevering/oplevering.mjs:282-288`; `migraties/1316-voortgang.sql:34-35`, `migraties/1391-oplevering-mailvoorstel.sql:3-4` |
| `projectstap` | Leest taken en inkoopregels; zet `orderstatus` op 5 en terug | `oplevering/oplevering.mjs:149`, `ontvangst/ontvangst.mjs:176`, `ontvangst/ontvangst.mjs:198`, `licentie/licentie.mjs:187` |
| `project_log` | Leest de regels met `in_rapport` | `oplevering/oplevering.mjs:222`; kolom `migraties/1241-projectlog-rapport.sql:6` |
| `projectdoc_punt` | Leest de plekken als items van Voortgang | `voortgang/routes.mjs:43` |
| `projectdoc`, `projectdoc_software` | Leest SLC en XProtect-versie | `licentie/licentie.mjs:119`, `licentie/licentie.mjs:337` |
| `offerte` | Leest offertes met akkoord voor punten, pakbonregels en de koppeling op SLC | `oplevering/oplevering.mjs:151`, `pakbon/pakbon.mjs:108`, `licentie/licentie.mjs:118`, `ontvangst/ontvangst.mjs:87` |
| `klant_contact` | Leest de mogelijke ontvangers | `voortgang/routes.mjs:57-59` |
| `mail_actie_beleid` | Beleid `ontvangst.verzendmail` (beginstand schaduw) en `orders.inkoopstatus` | `migraties/1260-ontvangst.sql:31-36`, `licentie/licentie.mjs:165` |
| `order_inkoop_actie` | Logboek van licentie vanzelf binnen, trigger `licentie` | `licentie/licentie.mjs:180-181`; `migraties/1261-ontvangst-digitaal.sql:4-5`, `migraties/1331-project-auto.sql:64-65` |
| `inbox` | Belletje bij Binnen (soort `ontvangst`, app `onderweg`) en bij licenties (soort `licentie`, app `licenties`) | `ontvangst/ontvangst.mjs:129`, `licentie/licentie.mjs:293`, `licentie/licentie.mjs:473`; `migraties/1260-ontvangst.sql:39-53`, `migraties/1470-licenties-overzicht.sql:20-33` |
| `push_toestel`, `app_users` | Toestellen voor de push bij Binnen | `ontvangst/ontvangst.mjs:242-248` |
| `audit_event` | Audit; het akkoord schrijft rechtstreeks | `oplevering/akkoord.mjs:215` |
| `feature_flag` | De vlaggen van [flags en instellingen](flags-en-instellingen.md) | via `vlag` uit `hulp.mjs` |
| `project`, `klant`, `projectfase`, `gebruiker` | Stamdata: lezen; licentie vanzelf binnen verhoogt `project.row_version` | `voortgang/routes.mjs:33`, `oplevering/oplevering.mjs:149`, `oplevering/oplevering.mjs:180-181`, `licentie/licentie.mjs:189` |
| `mailboxes`, `mailbox_grants`, `app_users` | De mailbox van de eigenaar voor de mailvoorstellen | `voortgang/routes.mjs:108-109` |

## Eenheden en vaste afspraken

- Prijzen in de scope in centen met twee decimalen (`numeric(14,2)`): de sheet rekent met prijzen als 154,308 (`scope/scope.mjs:21-22`, `migraties/1328-scope-levering.sql:14-16`). Gewicht in gram, op het scherm in kg (`scope/scope.mjs:57`, `scope/scope.mjs:157`).
- Datums als JJJJ-MM-DD; de dag in Amsterdam (`voortgang/routes.mjs:28`, `pakbon/pakbon.mjs:30`, `oplevering/oplevering.mjs:38`, `licentie/licentie.mjs:272`).
- Tokens, sessies, codes en PDF's als sha256 in hex (`oplevering/akkoord.mjs:26`, `migraties/1290-oplevering-akkoord.sql:16-19`).
- Orderstatus van een inkoopregel: 3 besteld, 4 bevestigd, 5 binnen (`ontvangst/scherm.js:5`, `ontvangst/ontvangst.mjs:5-8`).
- Het pakbonnummer: `PB-` plus jaar plus minstens drie cijfers (`migraties/1301-pakbon.sql:7`).
- De SLC: `M`, twee cijfers, een letter met twee cijfers, drie cijfers, twee cijfers, zes hex-tekens (`migraties/1490-licentie-addon-slc.sql:5`).
