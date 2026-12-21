# Project-documenten: gegevens

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `documenten` | Een Drive-document per project, optioneel bij een taak of ticket: titel, soort, status, versie, `drive_file_id` (uniek), url, mime, bron, `extern_id`, `aangemaakt_door`, `via_claude`, `row_version`, `kopie_stand`, `kopie_op`, `herkomst` | `migraties/1191-documenten.sql:8`; `herkomst` in `migraties/1359-project-alias-doc-geinstalleerd.sql:17` | `documenten/routes.mjs`; ook `werk/projecten.mjs:415-416` (lezen), `mail/projectbijlage.mjs:63` (schrijven), `werk/projectlog.mjs:50` (lezen) |
| `document_kopie` | De eigen kopie per document: bytes (tot 26.214.400), sha256, type, `drive_versie`, `opgehaald` | `migraties/1191-documenten.sql:37` | `documenten/routes.mjs` |
| `project_docmap` | Per project wat de regel van de documentatiemap deed: `gemaakt`, `fout` (met code) of `schaduw`, met de map-id | `migraties/1400-project-docmap.sql:4` | `docmap/docmap.mjs` |
| `projectdoc` | Eén regel per apparaat, toegangsregel of document: soort, naam, label, dek, plek, merk, model, serie, IP, MAC, firmware, gezien, login, wachtwoord (versleuteld), beugel, stand, notitie, instructie, link, `voor_klant`, `bewaakt`, `punt_id`, rol, groep, `row_version` | `migraties/1138-projectdoc.sql:6`; kolommen in `migraties/1143-projectdoc-foto.sql:6`, `migraties/1197-projectdoc-toegang.sql:5-6`, `migraties/1220-projectdoc-plekken.sql:22`, `migraties/1319-mijndzt-klopt.sql:5`, `migraties/1359-project-alias-doc-geinstalleerd.sql:7-8`, `migraties/1420-projectdoc-punten.sql:21-24`, `migraties/1425-neryx-documentatie.sql:17-19` | `werk/projectdoc.mjs`, `werk/projectdoc-import.mjs`, `neryx/doc.mjs`; gelezen door meer modules, zie [koppelingen](koppelingen.md) |
| `projectdoc_foto` | Foto's per regel (JPEG, PNG, WebP, tot 4.000.000 bytes) met onderschrift | `migraties/1143-projectdoc-foto.sql:8` | `werk/projectdoc.mjs` |
| `projectdoc_modelfoto` | Eén foto per modelsleutel, voor alle projecten | `migraties/1144-projectdoc-modelfoto.sql:4` | `werk/projectdoc.mjs` |
| `projectdoc_tekening` | Tekening per project (afbeelding tot 6.000.000 bytes), naam, dek | `migraties/1145-projectdoc-tekening.sql:5` | `werk/projectdoc.mjs` |
| `projectdoc_pin` | Stip van een regel op een tekening, x en y als fractie | `migraties/1145-projectdoc-tekening.sql:17` | `werk/projectdoc.mjs` |
| `projectdoc_vervanging` | Vervanghistorie: oud en nieuw merk, model, serie, reden, ticket, wie | `migraties/1220-projectdoc-plekken.sql:6` | `werk/projectdoc.mjs` |
| `projectdoc_kabel` | De kabellijst: nummer, type, einden (`van_id`/`naar_id` of tekst), patchpaneel, poort, slot, lengte, bron `hand`, `artura` of `demo` | `migraties/1189-klantportaal.sql:31`; kolommen in `migraties/1228-projectdoc-kabel.sql:9-21` | `werk/projectdoc.mjs` (via `werk/engineering.mjs`); lezen met `KABEL_SELECT`, dat via `van_id` en `naar_id` ook `projectdoc` leest; `werk/engineering.mjs` schrijft zelf niets (`werk/engineering.mjs:130-139`). Tot 21 december 2026 stond dit bij Projecten |
| `projectdoc_engineering` | Per project de productenlijst, bron en wie; de kolom `kabels` wordt sinds 1228 niet meer gebruikt | `migraties/1226-projectdoc-engineering.sql:5`; `migraties/1228-projectdoc-kabel.sql:53-54` | `werk/projectdoc.mjs` |
| `projectdoc_punt` | Een plek: nr, naam, dek, plek, status, volgende stap, notitie, kenmerken | `migraties/1420-projectdoc-punten.sql:5` | `werk/projectdoc.mjs` |
| `projectdoc_versie` | De vorige waarden van een plek of apparaat, met wie en de bron `neryx` | `migraties/1420-projectdoc-punten.sql:27`; `bron` in `migraties/1425-neryx-documentatie.sql:20` | `werk/projectdoc.mjs`, `neryx/doc.mjs` |
| `neryx_box` | Een box per project: label, sha256 van de sleutel, actief, laatst gezien | `migraties/1425-neryx-documentatie.sql:8` | `neryx/doc.mjs`, `scripts/neryx-box.mjs` |
| `neryx_waarneming` | Wat Neryx zag: soort `nieuw`, `schaduw` of `twijfel`, sleutel, gegevens, status | `migraties/1425-neryx-documentatie.sql:23` | `neryx/doc.mjs`, `werk/projectdoc.mjs`, `scripts/neryx-box.mjs` |
| `toegang_verbinding` | Een verbinding: regel, project, wie, start, einde, `niet_gestopt` | `migraties/1465-toegang-verbinding.sql:5` | `werk/projectdoc.mjs` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Gemaakt in | Hoe |
|---|---|---|
| `project` | `001-basis.sql`; `drive_map_id` in `migraties/1191-documenten.sql:6` | gelezen; `drive_map_id` geschreven door `docmap/docmap.mjs:86` |
| `klant` | `001-basis.sql` | gelezen (naam, `demo`) |
| `projectstap`, `werkitem` | `1046-projectsoort.sql`, `1020-werk.sql` | gelezen (taak en ticket bij een document; tickets bij storingen) |
| `apparaat`, `apparaat_melding` | `migraties/1135-storingen.sql:8`, `migraties/1135-storingen.sql:23` | gelezen; `apparaat.projectdoc_id` geschreven door `werk/projectdoc.mjs:296` |
| `product`, `product_media` | `013-producten.sql`, `migraties/981-productmedia.sql:5` | gelezen voor de catalogusfoto |
| `project_partner` | `migraties/1139-partner.sql:8` | gelezen door `isPartnerVan` (`werk/partner.mjs:9-10`) |
| `gebruiker` | `001-basis.sql` | gelezen (naam in geschiedenis en verbindingen) |
| `instelling` | `migraties/011-facturen.sql:16` | sleutel `project_docmap` gelezen en geschreven door `docmap/docmap.mjs:94`, `docmap/docmap.mjs:103` |
| `feature_flag` | `006-koppelingen-en-flags.sql` | via `vlag`; geschreven door `scripts/neryx-box.mjs:19` |
| `audit_event`, `command_receipt` | `004-audit-en-idempotentie.sql` | via `audit` en de mutatielaag van de server |

## Eenheden en vaste afspraken

- Een wachtwoord is een envelop die begint met `v1.`, versleuteld met de kluis en de context `projectdoc:<project>` (`migraties/1138-projectdoc.sql:19`, `werk/projectdoc.mjs:45`).
- IP staat als tekst, ook "DHCP" (`migraties/1138-projectdoc.sql:17`); MAC als 12 kleine hexadecimale tekens (`migraties/1425-neryx-documentatie.sql:17`, `neryx/doc.mjs:21`).
- De plek van een stip is een fractie van 0 tot 1 van breedte en hoogte (`migraties/1145-projectdoc-tekening.sql:20-21`).
- Lengte van een kabel in meters met één decimaal (`migraties/1189-klantportaal.sql`, kolom `lengte_m numeric(7,1)`).
- Afbeeldingen en kopieën staan als `bytea` in de database, niet als bestand (`migraties/1143-projectdoc-foto.sql:11`, `migraties/1145-projectdoc-tekening.sql:10`, `migraties/1191-documenten.sql:39`).
- Datums in de PDF's en tellingen per dag in Europe/Amsterdam (`werk/projectdoc.mjs:477`, `werk/projectdoc.mjs:691`).
