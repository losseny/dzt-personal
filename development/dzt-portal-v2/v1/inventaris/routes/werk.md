# Routes: werk

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `werk/escalatie.mjs`

- `GET /api/supportdienst` (regel 213)
- `PUT /api/supportdienst` (regel 238)

## `werk/overleg.mjs`

- `POST /api/werkupdate` (regel 158)
- `GET /api/werkupdates` (regel 181)
- `GET /api/werkupdate` (regel 191)
- `POST /api/werkupdate/:id/antwoord` (regel 201)
- `GET /api/werkoverdracht` (regel 225)
- `POST /api/werkoverdracht` (regel 232)
- `PUT /api/werkoverdracht/:id` (regel 243)
- `POST /api/werkoverdracht/:id/keuze` (regel 260)

## `werk/projectauto.mjs`

- `GET /api/projectaandacht` (regel 366)
- `POST /api/projectauto/:id` (regel 383)

## `werk/projectdoc.mjs`

- `POST /api/projectdocpunt/:id` (regel 190)
- `PUT /api/projectdocpunt/:id` (regel 200)
- `DELETE /api/projectdocpunt/:id` (regel 214)
- `GET /api/projectdocpunt/:id/geschiedenis` (regel 225)
- `GET /api/projectdocrij/:id/geschiedenis` (regel 230)
- `GET /api/projectdoc/:id` (regel 235)
- `POST /api/projectdocmelding/:id` (regel 280)
- `POST /api/projectdocgevonden/:id` (regel 301)
- `POST /api/projectdoc/:id` (regel 321)
- `PUT /api/projectdocrij/:id` (regel 333)
- `POST /api/projectdocrij/:id/vervang` (regel 351)
- `POST /api/projectdocrij/:id/voorklant` (regel 372)
- `DELETE /api/projectdocrij/:id` (regel 382)
- `POST /api/projectdocrij/:id/wachtwoord` (regel 395)
- `POST /api/projectdocrij/:id/verbind` (regel 407)
- `POST /api/projectdoc/:id/sessieeinde` (regel 414)
- `GET /api/projectdoc/:id/verbindingen` (regel 423)
- `POST /api/projectdocrij/:id/foto` (regel 433)
- `GET /api/projectdocfoto/:id` (regel 449)
- `DELETE /api/projectdocfoto/:id` (regel 455)
- `GET /api/projectdocrij/:id/storingen` (regel 466)
- `GET /api/projectdocmodel/:id` (regel 492)
- `PUT /api/projectdocmodel/:id` (regel 501)
- `DELETE /api/projectdocmodel/:id` (regel 517)
- `GET /api/projectdoctekeningen/:id` (regel 527)
- `POST /api/projectdoctekeningen/:id` (regel 534)
- `GET /api/projectdoctekening/:id` (regel 550)
- `PUT /api/projectdoctekening/:id` (regel 557)
- `DELETE /api/projectdoctekening/:id` (regel 587)
- `GET /api/projectdocengineering/:id` (regel 600)
- `GET /api/projectdockabels/:id` (regel 615)
- `POST /api/projectdockabels/:id` (regel 632)
- `PUT /api/projectdockabels/:id` (regel 643)
- `PUT /api/projectdockabel/:id` (regel 659)
- `DELETE /api/projectdockabel/:id` (regel 672)
- `GET /api/projectdockabellijst/:id` (regel 686)
- `POST /api/projectdocengineering/:id` (regel 699)
- `GET /api/projectdocschema/:id` (regel 757)

## `werk/projecten.mjs`

- `GET /api/werkprojecten` (regel 276)
- `GET /api/werkprojecten/:id` (regel 336)
- `POST /api/werkprojecten/:id/partner` (regel 454)
- `POST /api/werkprojecten` (regel 471)
- `PUT /api/werkprojecten/:id` (regel 496)
- `POST /api/werkprojecten/:id/klantdocument` (regel 536)
- `POST /api/werkprojecten/:id/klantdocumentzicht` (regel 550)
- `POST /api/werkprojecten/:id/klantdocumentweg` (regel 559)
- `POST /api/werkprojecten/:id/samenvoegen` (regel 571)
- `POST /api/werkprojecten/:id/afronden` (regel 581)
- `POST /api/werkprojecten/:id/fases` (regel 592)
- `PUT /api/projectfases/:id` (regel 617)
- `DELETE /api/projectfases/:id` (regel 634)
- `POST /api/projectfases/:id/af` (regel 653)
- `GET /api/projecttemplates` (regel 675)
- `POST /api/werkprojecten/:id/template` (regel 687)
- `POST /api/werkprojecten/:id/vantemplate` (regel 705)
- `POST /api/werkprojecten/:id/soort` (regel 732)
- `POST /api/werkprojecten/:id/kolom` (regel 749)
- `POST /api/werkprojecten/:id/fasestand` (regel 774)
- `POST /api/projectstappen/:id/af` (regel 789)
- `POST /api/werkprojecten/:id/stappen` (regel 806)
- `PUT /api/projectstappen/:id` (regel 838)
- `DELETE /api/projectstappen/:id` (regel 934)
- `GET /api/projectstappen/:id/kennis` (regel 953)
- `GET /api/projectstappen` (regel 960)
- `GET /api/projectstappen/:id/uren` (regel 971)
- `GET /api/projectstappen/:id/opmerkingen` (regel 979)
- `GET /api/projectstappen/:id/foto` (regel 987)
- `POST /api/projectstappen/:id/opmerkingen` (regel 996)
- `POST /api/projectstappen/:id/escaleer` (regel 1020)
- `POST /api/werkprojecten/:id/aanvulling` (regel 1043)
- `POST /api/projectvoorstellen/:id` (regel 1099)

## `werk/projectlog.mjs`

- `GET /api/projectlog/:id` (regel 26)
- `POST /api/projectlog/:id` (regel 36)
- `POST /api/projectlog/:id/ongedaan` (regel 65)
- `PUT /api/projectlog/:id/rapport` (regel 74)

## `werk/projectnotitie.mjs`

- `GET /api/projectnotities/:id` (regel 128)
- `POST /api/projectnotities/:id` (regel 138)
- `POST /api/projectnotitie/:id/verwerkt` (regel 149)
- `GET /api/projectmeetingrapport/:id` (regel 164)
- `GET /api/projectmeetings/:id` (regel 174)
- `POST /api/projectmeetings/:id` (regel 185)
- `POST /api/projectmeetings/:id/afspraak` (regel 200)
- `PUT /api/projectnotitie/:id` (regel 221)
- `POST /api/projectnotitie/:id/opnieuw` (regel 235)

## `werk/routes.mjs`

- `GET /api/werk` (regel 256)
- `GET /api/werkdev` (regel 294)
- `GET /api/mijnwerk` (regel 311)
- `GET /api/werk/:id` (regel 317)
- `GET /api/werk/:id/foto` (regel 407)
- `GET /api/werk/:id/bijlage` (regel 419)
- `PUT /api/werk/:id` (regel 439)
- `POST /api/werk/:id/oppakken` (regel 445)
- `POST /api/werk/:id/stagepool` (regel 460)
- `POST /api/werkbulk` (regel 481)
- `POST /api/werk/:id/uitleg` (regel 511)
- `POST /api/werk/:id/sluit` (regel 549)
- `POST /api/werk/:id/heropen` (regel 565)
- `POST /api/werk/:id/contact` (regel 579)
- `POST /api/werk/:id/opmerking` (regel 595)
- `POST /api/werk` (regel 623)
- `GET /api/werklabels` (regel 644)
- `POST /api/werklabels` (regel 650)
- `PUT /api/werklabels/:id` (regel 659)
- `GET /api/werkwie` (regel 685)
- `GET /api/werkcijfers` (regel 708)
- `GET /api/werkterugkerend` (regel 737)
- `POST /api/werkterugkerend` (regel 748)
- `PUT /api/werkterugkerend/:id` (regel 756)
- `POST /api/werk/:id/uren` (regel 770)
- `POST /api/werk/:id/timer` (regel 784)

## `werk/storing.mjs`

- `GET /api/werkstoringen` (regel 284)
- `POST /api/werkstoringen/:id/ticket` (regel 304)

## `werk/support.mjs`

- `GET /api/werk/:id/kennis` (regel 289)
- `POST /api/werk/:id/antwoord` (regel 300)
- `GET /api/werkruis` (regel 329)
- `POST /api/werkruis/:id/ticket` (regel 337)
- `GET /api/werkintake` (regel 358)

## `werk/troubleshoot.mjs`

- `GET /api/werk/:id/troubleshoot` (regel 238)
- `POST /api/werk/:id/troubleshoot` (regel 243)
- `POST /api/werk/:id/troubleshootartikel` (regel 266)
