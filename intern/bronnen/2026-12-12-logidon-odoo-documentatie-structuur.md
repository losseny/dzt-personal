# Bron: opbouw van de documentatie van Logidon Odoo (Vorteq), van een USB-stick

- **Wat het is:** een overzicht van de mappen en bestandsnamen van de documentatie van het project Logidon Odoo (Vorteq),
  gemaakt van een USB-stick (`vorteq/logidon-odoo/`). Alleen de opbouw; de inhoud van de documenten is niet gelezen,
  behalve de hoofd-README.
- **Van / aan:** aangeleverd door Losseny in de sessie van 12 december 2026 (bestand
  `logidon-odoo-documentatie-structuur.md`). Wie het overzicht maakte: [onbekend].
- **Datum:** bekeken op 12 december 2026 (volgens de kop van het bestand).
- **Waarom het hier staat:** inspiratie voor de bespreking van de klantdocumentatie
  ([../klantdocumentatie-bespreking.md](../klantdocumentatie-bespreking.md)). Gevraagd door Losseny, 12 december 2026:
  *"kunnen we hier wat inspiratie uit halen??"*
- **Opgeslagen door:** Claude, 12 december 2026. Tekst ongewijzigd.

---

# Logidon Odoo — opbouw van de documentatie

> Bron: USB-stick → `vorteq/logidon-odoo/` (bekeken op 2026-12-12)
> Alleen mappen en bestandsnamen geïnventariseerd; inhoud van documenten niet gelezen (behalve de hoofd-README).

## Twee docs-locaties

| Map | Omvang |
|---|---|
| `documentation/` | 1.743 bestanden, ~33 MB (de echte documentatie) |
| `migrations/exact/docs/` | 4 losse documenten over de Exact-migratie |

## Conventies van `documentation/`

- **Taal en doel:** Nederlands, voor ontwikkelaars/beheerders bij Vorteq. De map *vat samen en verwijst*: de code is de technische waarheid, het *waarom* van grote besluiten staat in de ADR's onder `.opencode/adr/`.
- **Statusblok** bovenaan elk inhoudelijk document:
  ```markdown
  > **Status:** gebouwd | deels gebouwd | gepland | vervallen
  > **Geldt voor:** generiek (alle Logidon-klanten) | Jodika
  > **Gecontroleerd tegen:** `develop` @ `<korte-sha>` op <JJJJ-MM-DD>
  > **Code:** `<pad>`, `<pad>`
  > **Bronnen:** JOD-0xx, ADR 00xx, `<document>`
  ```
- **Index per map:** elke map heeft een `README.md` (zonder statusblok).
- **Naamgeving:** documenten met datum heten `JJJJ-MM-DD - Titel.md`. Klantwensen zijn genummerd **JOD-001 t/m JOD-147**.
- **Bestandstypen:** 1.731 md, 4 pdf, 3 xlsx, 2 patch, 1 zip, 1 csv, 1 txt.

### Verhouding tot andere bronnen

| Bron | Rol |
|---|---|
| Code in de repository | Technische waarheid |
| `.opencode/adr/` | Onveranderlijke architectuurbesluiten |
| `documentation/` | Plannen, werkdocumenten en klantcorrespondentie |
| `README.md`, `LOCAL-SETUP.md`, `deploy/…/README.md` | Gebruikers- en beheerdocumentatie |
| `AGENTS.md`, `.opencode/skills/` | Guidance voor mens en AI |

Rangorde bij tegenstrijdigheid: `00-introductie/context/bronnen-en-rangorde.md` en `AGENTS.md`.

## Mapstructuur (aantal bestanden tussen haakjes)

```
documentation/
├── README.md                 ← hoofdindex, statusblok-conventie, bronnen-rangorde
├── _sjablonen/ (7)           ← templates: beslissing, functionaliteit, instructie, map-readme, module, rol
│
├── 00-introductie/ (8)
│   ├── start/                wat-is-logidon-odoo, begrippen, leesroute
│   └── context/              bronnen-en-rangorde, klanten-en-bedrijven
│
├── 01-architectuur/ (10)
│   ├── overzicht/            systeemoverzicht, repository-structuur
│   ├── scheiding/            generiek-versus-klantspecifiek, image-en-addon-paden
│   └── omgevingen/           omgevingen, branch-en-image-model
│
├── 02-beslissingen/ (133)
│   ├── project/
│   │   ├── adr/              adr-overzicht + per thema (beveiliging-en-audit, platform-en-infrastructuur,
│   │   │                     taal-en-vertaling, werkwijze-en-levering)
│   │   └── functioneel/      functioneel-generiek
│   ├── klanten/jodika/       bedrijven-en-inrichting, boekhouding-en-migratie (52 KB), communicatie,
│   │                         functionele-besluiten, integraties, rollen-en-rechten
│   └── vragen-en-antwoorden/ 12 thema-mappen met Q&A met de klant:
│                             openstaande-punten (56), kingpack-gedeeld-magazijn (21), boekhouding (12),
│                             voorraad-en-ontvangst (4), besluiten-2026-09-10, sms-bij-levering,
│                             jod-001-verkooprechten, jod-007-voorraadmodel, jod-017-inkoopdocumenten,
│                             jod-052-rolvragen, e-mail-en-betalingen, staging-feedback
│
├── 03-platform/ (26)
│   ├── stacks/               stacks-json, compose-bootstrap, bind-mounts, templates, basisinrichting,
│   │                         stack-aanmaken-en-bijwerken
│   ├── image-en-ci/          dockerfile, github-actions, per-klant-image, tags-en-traceerbaarheid
│   ├── deployment/           deploy-workflow, deliverypakket, hosting, reverse-proxy, klant-onboarding
│   ├── back-up-en-herstel/   back-up, controle-en-alarmering, herstelproef
│   └── beheer/               scripts-overzicht, secrets-en-credentials
│
├── 04-beveiliging/ (24)
│   ├── model/                rollenmodel, rechtenmatrix
│   ├── mechanismen/          acl, record-rules, veldbeveiliging, groepen-en-implied, menus-en-rapporten,
│   │                         gecontroleerde-sudo, audit-en-logging
│   ├── rollen/               backoffice, chauffeur-picker, functioneel-beheerder, technisch-beheerder,
│   │                         inkoop, magazijnbeheerder, magazijnmedewerker, planner, verkoop
│   └── testen/               testaanpak
│
├── 05-modules/ (17)
│   ├── gedeeld/              logidon-security, logidon-stock-packaging, vorteq-image-smoketest
│   ├── jodika/               jodika-account, -delivery, -intercompany, -magento-access, -magento-categories,
│   │                         -mail, -new-customer-source, -security-david, -warehouse
│   └── derden/               emipro-magento-connector
│
├── 06-functionaliteiten/ (76)   ← generiek, per proces; elke map heeft een testplan-*.md
│   ├── verkoop/ (16)         adressen-op-het-contact, algemene-voorwaarden, beloningsknop, btw-per-orderregel,
│   │                         directe-verkoop, korting-en-loyaliteit, korting-op-documenten, leverdatum,
│   │                         offerte-acties, orderdatum-en-contactadressen, prijslijsten-en-klantprijzen,
│   │                         prijswijziging-als-korting, pro-formafactuur, verkoper-en-overige-info
│   ├── magazijn/ (13)        afkeuren, geplande-inventarisaties, goederenontvangst, locaties-en-interne-verplaatsingen,
│   │                         minimumvoorraad-en-bijbestellen, ontvangstafwijkingen-en-scannen, ontvangsthandtekening,
│   │                         vervallen-lots, voorraadcorrectie, voorraadmodel-stuk-doos-pallet, voorraad-op-orderregels
│   ├── inkoop/ (12)          inkoopadvies-en-forecast, inkoopdocumenten-afdrukken, inkoopprijs-synchronisatie,
│   │                         inkooprol-en-bevestigen, landed-cost, leverancierscreditnota, leveranciersfacturen,
│   │                         ontvangst-na-bevestiging-leverancier, retour-aan-leverancier, verwachte-levering
│   ├── levering-en-facturatie/ (9)  afhalen-en-verzendwijzen, afleveradres-en-stelling-op-de-levering,
│   │                         afleverinstructies, chauffeur-levering-en-pakbon, creditnota-met-reden,
│   │                         factureren-op-geleverde-hoeveelheden, factuur-na-afgeronde-levering
│   ├── financieel/ (8)       bankgegevens-relaties, betalingen-zien, factuurnummer, factuur-per-post,
│   │                         financiele-toegang, klantbetalingen
│   ├── communicatie/ (6)     chatkanalen-per-rol, documentbestandsnamen, functionele-e-mailadressen,
│   │                         taal-en-foutmeldingen
│   ├── producten/ (6)        audit-productstamgegevens, productbeheer, producten-zoeken, productinformatie-pdf
│   └── rapportages/ (5)      benelux-provincies, mijn-verkopen-en-offertes, nieuwe-klanten
│
├── 07-klanten/jodika/ (357)    ← grootste klantdeel
│   ├── README, feedbacktrajecten, rol-david
│   ├── 2026-10-12 / 2026-10-19 - Overzicht voor Jodika wat is klaar en wat komt nog (.md + .pdf)
│   ├── 2026-10-12 - Feedbackformulier voor medewerkers (.md + .pdf)
│   ├── feedback/ (309)
│   │   ├── ~17 intake-documenten (2026-09-10 … 2026-10-21), bronbestand .txt,
│   │   │   "Magazijn stelling indeling Jodika producten incompleet.xlsx"
│   │   └── jod-001-… t/m jod-147-…/   ← 1 map per klantwens, meestal README + 1 detaildoc
│   │       (uitzonderingen: jod-007 ontwerp/testplan/onderzoek-barcode-verpakkingen;
│   │        jod-044 .patch + .zip van de Emipro-connector; jod-045 .patch; jod-121 voorbeeld-pdf)
│   ├── datamigratie-exact/   pijplijn, rekeningschema-en-btw, factuurhistorie-onderzoek,
│   │                         factuurnummering-en-incasso, scripts, testdata-en-anonimisering, status-en-open-punten
│   ├── inrichting/           bedrijfsgegevens, branding, rapportlayouts-exact, stappen-per-omgeving,
│   │                         uitrol-staging (2026-10-12/17/19/20), opschoning-magento-staging-2026-10-14,
│   │                         2026-10-12 - Testomgeving bijgewerkt en nog te doen
│   ├── integratie-magento/   connector, emipro-magento-bron, handleiding-emipro-v19, instellingen-connector-kingpack,
│   │                         webhooks-en-authenticatie, ip-allowlist, koppeltest-productiewebshop-2026-10-14,
│   │                         onderzoek-annuleren-en-terugbetalen, proef-ongewijzigde-connector, proef-rechtstreeks-leveren
│   └── functionaliteiten/    barcodes-en-etiketten, contacttags, e-mailtemplates-en-afzenders, magazijnstellingen,
│                             productarchivering-magento, verzendwijzen-en-tarieven, voorraadtelling, testplan
│
├── 08-ontwikkelen/ (15)
│   ├── werkwijze/            werkwijze, documentatie-bijhouden
│   ├── omgeving/             lokale-omgeving, dev-stack-en-modules-bijwerken, module-toevoegen
│   ├── testen/               testen-en-valideren, valkuilen, vertalingen
│   └── guidance/             agent-guidance, instructiedocumenten
│
├── 09-roadmap/ (370)
│   ├── projectstatus/ (351)  ← snapshots "JJJJ-MM-DD-N - Projectstatus.md", 2026-09-27 t/m 2026-10-23
│   ├── openstaand/           blokkades, open-vragen, technische-schuld, 2026-09-27 toetsing
│   ├── jodika/               prioriteiten, open-vragen,
│   │                         multi-company-jodika-kingpack/ (toekomstig traject, bevindingen koppeling,
│   │                           plan koppeling webshop Kingpack),
│   │                         sup-afvalbeheerbijdrage-emballage/,
│   │                         openstaande-branches/ (productcategorieën, niet gemerged)
│   └── documentatie/         vervolg-documentatie
│
├── 10-referentie/ (12)
│   ├── indexen/              jod-index, adr-per-onderwerp
│   ├── naslag/               modellen-en-velden, woordenlijst, make-targets
│   └── bijlagen/             Gebruiker (res.users).xlsx, Toegangsgroepen (res.groups).xlsx,
│                             Module (ir.module.module).csv
│
├── 11-instructies/ (671, 111 mappen)   ← taakinstructies voor dev/AI + resultaten
│   │  Patroon per map: README
│   │                 + "JJJJ-MM-DD - Instructie <taak>.md"
│   │                 + resultaat "<datum>-<taak>-<JJJJMMDD-HHMM>.md"
│   ├── jod-001 … jod-145/    per JOD-item (grootste: jod-071 Kingpack-intercompany 98 bestanden,
│   │                         jod-084 36, jod-052 31, jod-066 22)
│   ├── chore-007 … chore-035/  onderhoudstaken
│   └── thematisch:           projectdocumentatie, documentatie-review, stabiliteit-develop, moduletests,
│                             browsercontrole-2026-09-28, bucket-a-testdrift, chauffeursfacturatie,
│                             flowcontrole, klantprijslijst-koppeling, testbestanden-importeren,
│                             uitrol-staging, voorraadcorrectie-kostprijs, technische-schuld-2026-09-28
│
└── 12-implementatie/ (15)    ← oudste laag (jul–aug 2026)
    2026-07-30 Implementatieplan Odoo Rollen, 2026-07-30 Rollenmatrix Odoo,
    2026-08-01 POC-003 Leverdatum logica, 2026-08-13 Plan robuuste Nederlandse basisinrichting,
    deel1 … deel7.md, testplan-handmatig (+ twee varianten inkoop/magazijn JOD-002-014)
```

## `migrations/exact/docs/`

```
2026-09-11 - Analyse Exact-testdata voor productiemigratie.md
2026-09-21 - Status Exact-migratie.md
jodika-exact-migratie/   2026-09-11 - Testresultaat importpijplijn Exact-testdata.md, testplan-l10n-nl.md
intern/                  (leeg)
```

## Leeswijzer

- **00 t/m 10** (~330 bestanden) is de samengevatte kennis. Begin bij `00-introductie/start/leesroute.md`.
- **07/feedback**, **09/projectstatus** en **11-instructies** (samen >1.300 bestanden) zijn vooral werkhistorie: intake, instructies en resultaten per JOD-item, plus statussnapshots. De actuele stand per klantwens staat in `10-referentie/indexen/jod-index.md`.
- Jodika/Kingpack is de enige klant in deze docs. Generieke Logidon-functionaliteit staat in **06**, Jodika-specifiek in **07**.
