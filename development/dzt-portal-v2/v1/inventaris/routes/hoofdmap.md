# Routes: (root)

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `bank.mjs`

- `POST /api/bankinvoer` (regel 217)
- `GET /api/geld` (regel 254)
- `GET /api/geldcategorieen` (regel 289)
- `GET /api/geldindelen` (regel 294)
- `POST /api/geldindelen` (regel 309)
- `GET /api/banktransacties` (regel 329)
- `POST /api/banktransacties/:id/koppel` (regel 337)

## `care.mjs`

- `GET /api/care` (regel 122)
- `GET /api/carestart/:id` (regel 141)
- `POST /api/care` (regel 149)
- `PUT /api/care/:id` (regel 169)
- `GET /api/carereis` (regel 198)
- `POST /api/carereis/:id/klaar` (regel 225)
- `POST /api/care/:id/voorstel` (regel 233)

## `declaraties.mjs`

- `GET /api/declaraties` (regel 74)
- `POST /api/declaraties` (regel 82)
- `PUT /api/declaraties/:id` (regel 94)
- `POST /api/declaraties/:id/rit` (regel 113)
- `DELETE /api/declaraties/:id` (regel 121)
- `POST /api/declaraties/:id/correctie` (regel 129)
- `GET /api/bonopslag` (regel 143)
- `PUT /api/bonopslag` (regel 144)
- `GET /api/declaraties/:id/bon` (regel 151)

## `facturen.mjs`

- `GET /api/factureerbaar` (regel 226)
- `GET /api/factureerbaar/:id` (regel 253)
- `GET /api/facturen` (regel 260)
- `GET /api/facturenharvest` (regel 281)
- `GET /api/facturen/:id` (regel 302)
- `POST /api/facturen` (regel 327)
- `PUT /api/facturen/:id/klant` (regel 381)
- `PUT /api/facturen/:id` (regel 400)
- `GET /api/povoorstellen` (regel 443)
- `POST /api/povoorstellen/:id/ja` (regel 449)
- `POST /api/povoorstellen/:id/nee` (regel 471)
- `POST /api/facturen/:id/annuleer` (regel 482)
- `POST /api/facturen/:id/uitgeven` (regel 498)
- `GET /api/facturen/:id/pdf` (regel 552)
- `GET /api/facturen/:id/proforma` (regel 555)
- `POST /api/facturen/:id/credit` (regel 558)
- `POST /api/facturen/:id/overdracht` (regel 579)
- `POST /api/harvestbetaling` (regel 591)
- `POST /api/facturen/:id/betaling` (regel 594)
- `POST /api/facturen/:id/mailconcept` (regel 611)
- `POST /api/facturen/:id/proformaconcept` (regel 633)
- `POST /api/facturen/:id/mailcontrole` (regel 643)
- `GET /api/factuurexport` (regel 650)
- `GET /api/instellingen` (regel 664)
- `PUT /api/instellingen` (regel 668)

## `klaargezet.mjs`

- `GET /api/klaargezet` (regel 28)
- `GET /api/klaargezet/:id` (regel 29)

## `koppeling.mjs`

- `POST /api/koppelen` (regel 92)
- `GET /api/koppelingen` (regel 127)
- `POST /api/koppelingen` (regel 142)
- `GET /api/notiondeals` (regel 160)

## `notion-notities.mjs`

- `GET /api/notionnotities` (regel 118)
- `PUT /api/notionnotities` (regel 126)

## `notities.mjs`

- `GET /api/notities` (regel 90)
- `GET /api/notities/:id` (regel 107)
- `POST /api/notities/:id/vragen` (regel 130)
- `POST /api/notitiefoto` (regel 150)
- `POST /api/notities/:id/todo` (regel 166)
- `GET /api/klanten/:id/dossier` (regel 186)
- `POST /api/notities/:id/dossier` (regel 202)
- `POST /api/dossier/:id` (regel 223)
- `GET /api/voorbereiden/:id` (regel 255)
- `POST /api/notities` (regel 265)
- `PUT /api/notities/:id` (regel 284)
- `POST /api/notities/:id/aanvullen` (regel 304)
- `POST /api/notities/:id/terug` (regel 312)
- `DELETE /api/notities/:id` (regel 322)

## `overstap.mjs`

- `GET /api/overstap` (regel 12)

## `producten.mjs`

- `GET /api/producten` (regel 273)
- `GET /api/producten/:id` (regel 283)
- `POST /api/producten` (regel 294)
- `PUT /api/producten/:id` (regel 306)
- `POST /api/producten/:id/prijs` (regel 329)
- `GET /api/productrollen` (regel 349)
- `POST /api/productrollen` (regel 355)
- `GET /api/prijsregels` (regel 368)
- `POST /api/prijsregels` (regel 377)
- `GET /api/leveranciers` (regel 393)
- `POST /api/leveranciers` (regel 400)
- `POST /api/leveranciercontacten` (regel 416)
- `PUT /api/leveranciercontacten/:id` (regel 444)
- `GET /api/producten/:id/foto` (regel 460)
- `PUT /api/producten/:id/media` (regel 467)

## `reiskosten.mjs`

- `GET /api/projectreiskosten/:id` (regel 282)
- `GET /api/projectreiskosten/:id/overzicht` (regel 298)
- `PUT /api/projectreiskosten/:id` (regel 303)
- `POST /api/projectreiskosten/:id/gepland` (regel 319)
- `POST /api/projectreiskosten/:id/gepland-weg` (regel 331)

## `ritnalopen.mjs`

- `GET /api/ritnalopen` (regel 18)

## `ritten.mjs`

- `GET /api/ritten` (regel 181)
- `GET /api/ritvergoeding` (regel 203)
- `POST /api/ritten` (regel 212)
- `PUT /api/ritten/:id` (regel 222)
- `POST /api/ritten/:id/correctie` (regel 235)
- `DELETE /api/ritten/:id` (regel 246)
- `GET /api/rittenoverzicht` (regel 255)
- `GET /api/ritexport` (regel 313)
- `POST /api/ritexport` (regel 327)
- `GET /api/ritexport/:id/csv` (regel 343)
- `POST /api/ritexport/:id/verwerkt` (regel 360)
- `GET /api/ritdoorbelasting` (regel 369)
- `POST /api/ritdoorbelasting` (regel 374)
- `POST /api/amexinvoer` (regel 384)
- `POST /api/amexkoppel` (regel 422)
- `GET /api/rittarieven` (regel 436)
- `POST /api/rittarieven` (regel 441)

## `sales.mjs`

- `GET /api/offertes` (regel 676)
- `GET /api/offertes/:id` (regel 688)
- `POST /api/offertes` (regel 720)
- `POST /api/offertevoorbeeld` (regel 724)
- `POST /api/offerteimport` (regel 757)
- `POST /api/offertes/:id/koppeling` (regel 836)
- `DELETE /api/offertes/:id` (regel 858)
- `POST /api/offertes/:id/schema` (regel 869)
- `POST /api/offerteconcept` (regel 883)
- `POST /api/offertewizard` (regel 962)
- `PUT /api/offertes/:id` (regel 979)
- `POST /api/offertes/:id/tekeningen` (regel 1032)
- `GET /api/offertetekeningen/:id` (regel 1049)
- `DELETE /api/offertetekeningen/:id` (regel 1055)
- `POST /api/offertes/:id/bewerkbaar` (regel 1069)
- `POST /api/offertes/:id/pdf` (regel 1078)
- `GET /api/offertes/:id/html` (regel 1105)
- `GET /api/conceptoffertes/:id/pdf` (regel 1117)
- `GET /api/conceptoffertes` (regel 1123)
- `GET /api/conceptoffertes/:id` (regel 1130)
- `GET /api/offertes/:id/pdf` (regel 1145)
- `POST /api/offertes/:id/status` (regel 1161)
- `GET /api/offertelessen` (regel 1181)
- `POST /api/offertelessen` (regel 1182)
- `DELETE /api/offertelessen/:id` (regel 1192)
- `POST /api/offertes/:id/review` (regel 1199)
- `POST /api/offertes/:id/mailconcept` (regel 1210)
- `POST /api/offertes/:id/mailcontrole` (regel 1231)

## `server.mjs`

- `GET /api/ik` (regel 654)
- `GET /api/schakelaars` (regel 680)
- `GET /api/achtergrond` (regel 686)
- `GET /api/lijsten` (regel 697)
- `GET /api/uren` (regel 698)
- `POST /api/uren` (regel 699)
- `PUT /api/uren/:id` (regel 708)
- `DELETE /api/uren/:id` (regel 721)
- `GET /api/rapport` (regel 732)
- `GET /api/audit` (regel 744)
- `POST /api/gebruikers` (regel 751)
- `PUT /api/gebruikers/:id` (regel 760)
- `POST /api/gebruikers/:id/toegang` (regel 789)
- `POST /api/gebruikers/:id/ontkoppel` (regel 800)
- `DELETE /api/gebruikers/:id` (regel 810)
- `POST /api/klanten` (regel 831)
- `PUT /api/klanten/:id` (regel 840)
- `POST /api/projecten` (regel 876)
- `PUT /api/projecten/:id` (regel 887)
- `POST /api/taken` (regel 914)
- `GET /api/learningceo` (regel 1032)

## `uren.mjs`

- `GET /api/weken` (regel 789)
- `POST /api/indienen` (regel 809)
- `POST /api/goedkeuren` (regel 825)
- `POST /api/terugsturen` (regel 839)
- `POST /api/uren/:id/correctie` (regel 855)
- `GET /api/timer` (regel 881)
- `POST /api/timer` (regel 884)
- `GET /api/tarieven` (regel 913)
- `POST /api/tarieven` (regel 921)
- `GET /api/agenda` (regel 935)
- `POST /api/agenda` (regel 947)
- `GET /api/urenvoorstel` (regel 958)
- `POST /api/urenvoorstel` (regel 967)
- `GET /api/agendakoppeling` (regel 996)
- `POST /api/agendakoppeling` (regel 1001)
- `GET /api/agendaterug` (regel 1038)

## `urenimport.mjs`

- `POST /api/urenvoorbeeld` (regel 195)
- `POST /api/urenimport` (regel 201)

## `vertrekadres.mjs`

- `GET /api/mijnvertrekadres` (regel 52)
- `PUT /api/mijnvertrekadres` (regel 57)
- `GET /api/ritafstand` (regel 74)
