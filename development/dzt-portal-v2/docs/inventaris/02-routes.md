# Routes

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Aantal gevonden routes: **751** in 116 bestanden.

| Module | Bestand | Routes |
|---|---|---|
| (root) | `bank.mjs` | 7 |
| (root) | `care.mjs` | 7 |
| (root) | `declaraties.mjs` | 9 |
| (root) | `facturen.mjs` | 25 |
| (root) | `klaargezet.mjs` | 2 |
| (root) | `koppeling.mjs` | 4 |
| (root) | `notion-notities.mjs` | 2 |
| (root) | `notities.mjs` | 14 |
| (root) | `overstap.mjs` | 1 |
| (root) | `producten.mjs` | 15 |
| (root) | `reiskosten.mjs` | 5 |
| (root) | `ritnalopen.mjs` | 1 |
| (root) | `ritten.mjs` | 17 |
| (root) | `sales.mjs` | 28 |
| (root) | `server.mjs` | 21 |
| (root) | `uren.mjs` | 16 |
| (root) | `urenimport.mjs` | 2 |
| (root) | `vertrekadres.mjs` | 3 |
| acquisitie | `acquisitie/routes.mjs` | 2 |
| amex | `amex/amex.mjs` | 10 |
| bedrijf | `bedrijf/bedrijf.mjs` | 1 |
| beveiliging | `beveiliging/bot.mjs` | 5 |
| care | `care/rapport.mjs` | 12 |
| chat | `chat/routes.mjs` | 9 |
| codex | `codex/publicatie.mjs` | 2 |
| content | `content/routes.mjs` | 9 |
| dag | `dag/routes.mjs` | 20 |
| declaraties | `declaraties/bundel.mjs` | 2 |
| deel | `deel/routes.mjs` | 5 |
| docmap | `docmap/docmap.mjs` | 1 |
| documenten | `documenten/routes.mjs` | 4 |
| eigentodo | `eigentodo/routes.mjs` | 5 |
| financien | `financien/routes.mjs` | 4 |
| fit | `fit/routes.mjs` | 3 |
| groei | `groei/leren.mjs` | 7 |
| groei | `groei/rapport.mjs` | 1 |
| groei | `groei/routes.mjs` | 2 |
| hr | `hr/routes.mjs` | 7 |
| huisstijl | `huisstijl/routes.mjs` | 5 |
| inbox | `inbox/routes.mjs` | 2 |
| inkoop | `inkoop/inkoop.mjs` | 12 |
| inkooporder | `inkooporder/inkooporder.mjs` | 5 |
| kantoor | `kantoor/dashboardkeuze.mjs` | 2 |
| kantoor | `kantoor/dossier.mjs` | 2 |
| kantoor | `kantoor/feedback.mjs` | 5 |
| kantoor | `kantoor/routes.mjs` | 2 |
| kantoor | `kantoor/tips.mjs` | 2 |
| kantoor | `kantoor/vraag.mjs` | 2 |
| kantoorscherm | `kantoorscherm/routes.mjs` | 3 |
| ketens | `ketens/routes.mjs` | 3 |
| klanten | `klanten/documenten.mjs` | 4 |
| klanten | `klanten/nieuw.mjs` | 3 |
| klanten | `klanten/routes.mjs` | 8 |
| klanten | `klanten/team.mjs` | 7 |
| klantportaal | `klantportaal/routes.mjs` | 21 |
| klus | `klus/templates.mjs` | 2 |
| learning | `learning/kennis-aanpassen.mjs` | 1 |
| learning | `learning/kennis.mjs` | 9 |
| learning | `learning/routes.mjs` | 11 |
| licentie | `licentie/licentie.mjs` | 2 |
| locatie | `locatie/routes.mjs` | 1 |
| mail | `mail/mailronde.mjs` | 2 |
| mail | `mail/regeltabel.mjs` | 5 |
| mail | `mail/routes.mjs` | 64 |
| marketing | `marketing/routes.mjs` | 14 |
| offboarding | `offboarding/routes.mjs` | 2 |
| ontvangst | `ontvangst/ontvangst.mjs` | 6 |
| oplevering | `oplevering/akkoord.mjs` | 2 |
| oplevering | `oplevering/oplevering.mjs` | 9 |
| opvolgen | `opvolgen/routes.mjs` | 2 |
| orders | `orders/orders.mjs` | 5 |
| pakbon | `pakbon/pakbon.mjs` | 6 |
| profiel | `profiel/routes.mjs` | 8 |
| regels | `regels/routes.mjs` | 2 |
| releases | `releases/releases.mjs` | 2 |
| salesapp | `salesapp/routes.mjs` | 2 |
| salesdb | `salesdb/kansen.mjs` | 8 |
| scherm | `scherm/routes.mjs` | 4 |
| scope | `scope/scope.mjs` | 1 |
| sectie | `sectie/sectie.mjs` | 1 |
| seizoen | `seizoen/routes.mjs` | 2 |
| stemnotitie | `stemnotitie/routes.mjs` | 1 |
| strategie | `strategie/routes.mjs` | 3 |
| team | `team/jedag.mjs` | 3 |
| teambord | `teambord/routes.mjs` | 3 |
| triage | `triage/routes.mjs` | 1 |
| urenapp | `urenapp/routes.mjs` | 16 |
| urenmcp | `urenmcp/limieten.mjs` | 2 |
| urenmcp | `urenmcp/mcp.mjs` | 2 |
| vandaag | `vandaag/doorzet.mjs` | 1 |
| vandaag | `vandaag/open.mjs` | 2 |
| vandaag | `vandaag/takenlijst.mjs` | 2 |
| vandaag | `vandaag/todo.mjs` | 2 |
| verbouwing | `verbouwing/routes.mjs` | 2 |
| verlof | `verlof/routes.mjs` | 3 |
| volgende | `volgende/volgende.mjs` | 1 |
| voortgang | `voortgang/routes.mjs` | 4 |
| vraagdzt | `vraagdzt/vraag.mjs` | 7 |
| webaanvraag | `webaanvraag/aanvraag.mjs` | 1 |
| webofferte | `webofferte/link.mjs` | 2 |
| webofferte | `webofferte/webofferte.mjs` | 5 |
| werk | `werk/escalatie.mjs` | 2 |
| werk | `werk/overleg.mjs` | 8 |
| werk | `werk/projectauto.mjs` | 2 |
| werk | `werk/projectdoc.mjs` | 38 |
| werk | `werk/projecten.mjs` | 33 |
| werk | `werk/projectlog.mjs` | 4 |
| werk | `werk/projectnotitie.mjs` | 9 |
| werk | `werk/routes.mjs` | 26 |
| werk | `werk/storing.mjs` | 2 |
| werk | `werk/support.mjs` | 5 |
| werk | `werk/troubleshoot.mjs` | 3 |
| werknemers | `werknemers/routes.mjs` | 1 |
| wieiswaar | `wieiswaar/routes.mjs` | 1 |
| wispr | `wispr/lezer.mjs` | 2 |
| zoek | `zoek/zoek.mjs` | 1 |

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

## `acquisitie/routes.mjs`

- `GET /api/acquisitie` (regel 33)
- `POST /api/acquisitie` (regel 58)

## `amex/amex.mjs`

- `GET /api/amexmaand` (regel 368)
- `GET /api/amexperioden` (regel 386)
- `POST /api/amexindelen` (regel 404)
- `POST /api/amexvoorstel` (regel 435)
- `POST /api/amexvoorstelnee` (regel 446)
- `GET /api/amexoverzicht` (regel 455)
- `POST /api/amexfleur` (regel 464)
- `GET /api/amexbetaling` (regel 480)
- `POST /api/amexvergoeding` (regel 493)
- `POST /api/amexinstelling` (regel 515)

## `bedrijf/bedrijf.mjs`

- `GET /api/bedrijf` (regel 91)

## `beveiliging/bot.mjs`

- `GET /api/beveiliging` (regel 256)
- `POST /api/beveiliging/:id/offerte` (regel 272)
- `POST /api/beveiliging/:id/nee` (regel 294)
- `GET /api/projectdocsoftware/:id` (regel 302)
- `PUT /api/projectdocsoftware/:id` (regel 308)

## `care/rapport.mjs`

- `GET /api/carerapporten` (regel 504)
- `GET /api/carerapporten/:id` (regel 517)
- `POST /api/carerapporten/:id/verstuur` (regel 522)
- `GET /api/carecontract/:id/welkom` (regel 531)
- `POST /api/carecontract/:id/welkom` (regel 541)
- `GET /api/carerapporten/:id/pdf` (regel 550)
- `POST /api/carerapporten` (regel 559)
- `PUT /api/carerapporten/:id` (regel 571)
- `POST /api/carerapporten/:id/gecontroleerd` (regel 585)
- `POST /api/carerapporten/:id/goedkeuren` (regel 598)
- `POST /api/carerapporten/:id/heropen` (regel 626)
- `POST /api/carerapporten/:id/contract` (regel 635)

## `chat/routes.mjs`

- `GET /api/chat/:id/scherm` (regel 105)
- `POST /api/chat/:id/scherm` (regel 118)
- `GET /api/chat` (regel 160)
- `POST /api/chat` (regel 170)
- `GET /api/chat/:id` (regel 192)
- `POST /api/chat/:id/koppelbaar` (regel 214)
- `GET /api/chatkoppeling` (regel 231)
- `GET /api/chatkoppeling/:id` (regel 242)
- `POST /api/chat/:id` (regel 257)

## `codex/publicatie.mjs`

- `GET /api/codexpublicatie` (regel 29)
- `POST /api/codexpublicatie` (regel 36)

## `content/routes.mjs`

- `GET /api/content` (regel 49)
- `POST /api/content` (regel 54)
- `GET /api/content/:id` (regel 66)
- `PUT /api/content/:id` (regel 67)
- `POST /api/content/:id/render` (regel 83)
- `POST /api/content/:id/vertaal` (regel 100)
- `POST /api/content/:id/opruimen` (regel 109)
- `POST /api/content/:id/opnieuw` (regel 119)
- `DELETE /api/content/:id` (regel 128)

## `dag/routes.mjs`

- `POST /api/meetingvoorbereiding` (regel 614)
- `GET /api/meetingvoorbereiding` (regel 662)
- `GET /api/klantbriefing/:id` (regel 682)
- `GET /api/meeting` (regel 692)
- `POST /api/meeting` (regel 697)
- `GET /api/denktank` (regel 716)
- `GET /api/reis` (regel 730)
- `GET /api/reisbijlage` (regel 765)
- `GET /api/qr` (regel 792)
- `GET /api/lijst` (regel 824)
- `GET /api/moment` (regel 850)
- `GET /api/overzicht` (regel 866)
- `GET /api/dagtitels` (regel 953)
- `GET /api/routesteller` (regel 963)
- `GET /api/tegel` (regel 973)
- `POST /api/onderweg` (regel 998)
- `POST /api/afstand` (regel 1026)
- `POST /api/naarhuis` (regel 1052)
- `GET /api/dag` (regel 1083)
- `POST /api/voorbereiding` (regel 1152)

## `declaraties/bundel.mjs`

- `GET /api/bonakkoord` (regel 212)
- `POST /api/bonakkoord/:id` (regel 223)

## `deel/routes.mjs`

- `GET /api/gedeeld` (regel 88)
- `POST /api/gedeeld` (regel 98)
- `POST /api/gedeeld/:id/ticket` (regel 107)
- `POST /api/gedeeld/:id/weg` (regel 125)
- `POST /api/gedeeld/:id/opnieuw` (regel 133)

## `docmap/docmap.mjs`

- `POST /api/docmap/:id` (regel 140)

## `documenten/routes.mjs`

- `GET /api/projectdocumenten/:id` (regel 62)
- `POST /api/projectdocumenten/:id` (regel 74)
- `PUT /api/projectdocument/:id` (regel 103)
- `GET /api/projectdocument/:id/kopie` (regel 120)

## `eigentodo/routes.mjs`

- `GET /api/eigentodo` (regel 26)
- `POST /api/eigentodo` (regel 32)
- `PUT /api/eigentodo/:id` (regel 40)
- `DELETE /api/eigentodo/:id` (regel 46)
- `POST /api/eigentodo/:id/project` (regel 53)

## `financien/routes.mjs`

- `GET /api/financien` (regel 97)
- `GET /api/financienkort` (regel 102)
- `POST /api/financien` (regel 114)
- `POST /api/financienhistorie` (regel 169)

## `fit/routes.mjs`

- `GET /api/fit` (regel 35)
- `POST /api/fit` (regel 40)
- `GET /api/fitexport` (regel 53)

## `groei/leren.mjs`

- `GET /api/leren` (regel 568)
- `GET /api/leren/:id` (regel 571)
- `POST /api/leren/:id/vraag` (regel 583)
- `GET /api/leren/:id/werkblok` (regel 607)
- `POST /api/leren/:id/werkblok` (regel 611)
- `GET /api/lerenkort` (regel 620)
- `POST /api/leren` (regel 626)

## `groei/rapport.mjs`

- `GET /api/groeirapport` (regel 252)

## `groei/routes.mjs`

- `GET /api/groei` (regel 97)
- `POST /api/groei` (regel 113)

## `hr/routes.mjs`

- `GET /api/hr` (regel 43)
- `POST /api/hr` (regel 63)
- `GET /api/hr/:id` (regel 77)
- `PUT /api/hr/:id` (regel 87)
- `POST /api/hr/:id/item` (regel 104)
- `PUT /api/hritem/:id` (regel 123)
- `GET /api/hritem/:id/bestand` (regel 141)

## `huisstijl/routes.mjs`

- `GET /api/huisstijl` (regel 88)
- `POST /api/stijldocumenten` (regel 98)
- `GET /api/stijldocumenten` (regel 142)
- `GET /api/stijldocumenten/:id/pdf` (regel 148)
- `POST /api/stijlmail` (regel 154)

## `inbox/routes.mjs`

- `GET /api/inbox` (regel 10)
- `POST /api/inbox` (regel 36)

## `inkoop/inkoop.mjs`

- `GET /api/inkoop` (regel 245)
- `GET /api/inkoopproject/:id` (regel 255)
- `POST /api/inkoopproject` (regel 264)
- `POST /api/inkoopexact` (regel 277)
- `POST /api/inkoop/:id/velden` (regel 287)
- `POST /api/inkoop/:id/iban` (regel 311)
- `POST /api/inkoopbetalen` (regel 322)
- `POST /api/inkoopbatch` (regel 337)
- `POST /api/inkoopverversen` (regel 367)
- `POST /api/inkoop/:id/pdf` (regel 381)
- `POST /api/inkoop/:id/status` (regel 392)
- `GET /api/inkoop/:id/bijlage` (regel 415)

## `inkooporder/inkooporder.mjs`

- `GET /api/inkooporders/:id` (regel 129)
- `GET /api/inkoopordertaak/:id` (regel 137)
- `POST /api/inkoopordertaak/:id` (regel 147)
- `POST /api/inkooporder/:id/intrekken` (regel 202)
- `GET /api/inkooporder/:id/pdf` (regel 223)

## `kantoor/dashboardkeuze.mjs`

- `GET /api/dashboardkeuze` (regel 38)
- `POST /api/dashboardkeuze` (regel 51)

## `kantoor/dossier.mjs`

- `GET /api/offertes/:id/dossier` (regel 215)
- `POST /api/offertes/:id/dossier` (regel 221)

## `kantoor/feedback.mjs`

- `GET /api/feedback` (regel 159)
- `POST /api/feedback` (regel 194)
- `POST /api/feedbackstand` (regel 259)
- `POST /api/feedbackantwoord` (regel 291)
- `GET /api/feedbackbeeld` (regel 302)

## `kantoor/routes.mjs`

- `GET /api/kantoor` (regel 333)
- `POST /api/kantoor` (regel 495)

## `kantoor/tips.mjs`

- `GET /api/boardtips` (regel 418)
- `POST /api/boardtips` (regel 419)

## `kantoor/vraag.mjs`

- `GET /api/vraag` (regel 151)
- `POST /api/vraag` (regel 159)

## `kantoorscherm/routes.mjs`

- `GET /api/dashboard` (regel 126)
- `GET /api/aanwezigheid` (regel 132)
- `POST /api/aanwezigheid` (regel 138)

## `ketens/routes.mjs`

- `GET /api/ketens` (regel 100)
- `GET /api/ketenplan` (regel 124)
- `POST /api/ketens` (regel 129)

## `klanten/documenten.mjs`

- `GET /api/klanten/:id/documenten` (regel 55)
- `POST /api/documenten` (regel 60)
- `GET /api/documenten/:id/pdf` (regel 79)
- `DELETE /api/documenten/:id` (regel 85)

## `klanten/nieuw.mjs`

- `GET /api/nieuweklant` (regel 127)
- `POST /api/nieuweklant` (regel 140)
- `POST /api/nieuweklantnee` (regel 184)

## `klanten/routes.mjs`

- `GET /api/klanten` (regel 240)
- `GET /api/klanten/:id` (regel 276)
- `GET /api/klanten/:id/logo` (regel 375)
- `POST /api/klanten/:id/samenvoegen` (regel 383)
- `POST /api/klanten/:id/profiel` (regel 392)
- `POST /api/werkklant/:id/technisch` (regel 399)
- `POST /api/klanten/:id/contact` (regel 406)
- `GET /api/klanten/:id/contact` (regel 417)

## `klanten/team.mjs`

- `GET /api/werkklanten` (regel 91)
- `GET /api/werkklant/:id` (regel 110)
- `GET /api/werkklant/:id/feiten` (regel 208)
- `GET /api/werkklant/:id/document` (regel 242)
- `POST /api/werkklant/:id/documentzicht` (regel 266)
- `POST /api/werkklant/:id/documenthtml` (regel 275)
- `GET /api/werkklant/:id/logo` (regel 297)

## `klantportaal/routes.mjs`

- `GET /api/mijn` (regel 250)
- `GET /api/mijnsysteemdoc/:id` (regel 394)
- `GET /api/mijntekening/:id` (regel 405)
- `GET /api/mijnmodel/:id` (regel 417)
- `GET /api/mijndocument/:id` (regel 429)
- `GET /api/mijnofferte/:id` (regel 443)
- `GET /api/mijnfactuur/:id` (regel 452)
- `POST /api/mijnakkoord` (regel 466)
- `POST /api/mijnwachtwoord` (regel 496)
- `POST /api/mijnvoorkeur` (regel 521)
- `POST /api/mijnvraag` (regel 539)
- `POST /api/mijnreactie` (regel 566)
- `POST /api/zendingen` (regel 606)
- `PUT /api/zending/:id` (regel 616)
- `POST /api/projectkabels/:id` (regel 633)
- `GET /api/klanttoegang` (regel 661)
- `POST /api/klanttoegang` (regel 680)
- `POST /api/klanttoegang/:id/intrekken` (regel 695)
- `POST /api/klanttoegang/:id/afmelden` (regel 710)
- `POST /api/klanttoegang/:id/uitnodiging` (regel 721)
- `POST /api/klanttoegang/:id/uitnodigingmail` (regel 731)

## `klus/templates.mjs`

- `GET /api/klus` (regel 72)
- `POST /api/klus` (regel 77)

## `learning/kennis-aanpassen.mjs`

- `POST /api/learningkennisaanpassen` (regel 143)

## `learning/kennis.mjs`

- `GET /api/learningkennis` (regel 374)
- `POST /api/learningkennisschrijf` (regel 379)
- `GET /api/learningkennisbeeld` (regel 397)
- `POST /api/learningkennisvraag` (regel 406)
- `GET /api/learningkennisexport` (regel 428)
- `GET /api/learningkennisbijlagen` (regel 457)
- `GET /api/learningkennisbijlage` (regel 464)
- `POST /api/learningkennisbijlage` (regel 474)
- `POST /api/learningkennisbijlage/:id/vervallen` (regel 497)

## `learning/routes.mjs`

- `GET /api/learning` (regel 267)
- `GET /api/learning/:id` (regel 274)
- `GET /api/learningals/:id` (regel 289)
- `GET /api/learningstagepdf` (regel 308)
- `GET /api/learningstagepdf/:id` (regel 314)
- `GET /api/learningfoto/:id` (regel 327)
- `GET /api/learningstatus` (regel 336)
- `POST /api/learning/:id/vraag` (regel 345)
- `GET /api/learningpush` (regel 372)
- `POST /api/learningpush` (regel 379)
- `POST /api/learning` (regel 401)

## `licentie/licentie.mjs`

- `GET /api/licenties` (regel 350)
- `POST /api/licenties` (regel 358)

## `locatie/routes.mjs`

- `GET /api/aanwezig` (regel 20)

## `mail/mailronde.mjs`

- `GET /api/mailronde` (regel 241)
- `POST /api/mailronde/:id/verplaats` (regel 254)

## `mail/regeltabel.mjs`

- `GET /api/mailregels` (regel 109)
- `POST /api/mailregels` (regel 110)
- `POST /api/mailregels/:id/stand` (regel 121)
- `POST /api/mailregelvolgorde` (regel 129)
- `DELETE /api/mailregels/:id` (regel 141)

## `mail/routes.mjs`

- `GET /mailboxes` (regel 564)
- `POST /mailboxes` (regel 566)
- `POST /mailboxes/:id/oauth/start` (regel 596)
- `GET /gmail/oauth/callback` (regel 606)
- `GET /mailboxes/:id/status` (regel 621)
- `POST /mailboxes/:id/sync` (regel 626)
- `POST /mailboxes/:id/disconnect` (regel 633)
- `GET /push` (regel 636)
- `POST /push` (regel 638)
- `DELETE /push/:id` (regel 647)
- `GET /vangnet` (regel 653)
- `POST /vangnet/vergelijk` (regel 655)
- `GET /werklijst` (regel 657)
- `POST /werkitems/:id/agenda` (regel 659)
- `GET /werkblok` (regel 662)
- `POST /werkblok` (regel 664)
- `POST /werkblok/weg` (regel 667)
- `POST /werkitems/:id` (regel 669)
- `POST /threads/:id/herinnering` (regel 681)
- `POST /threads/:id/werkitems` (regel 688)
- `POST /werkitems/:id/ongedaan` (regel 689)
- `GET /relaties` (regel 690)
- `GET /waiting` (regel 691)
- `GET /inbox` (regel 693)
- `GET /mailboxes/:id/labels` (regel 695)
- `POST /mailboxes/:id/labels` (regel 696)
- `GET /board` (regel 697)
- `GET /threads/:id` (regel 698)
- `POST /threads/:id/projectvoorstel` (regel 701)
- `POST /threads/:id/projectvoorstel/beslis` (regel 706)
- `POST /threads/:id/folder` (regel 714)
- `POST /threads/:id/ai-draft` (regel 718)
- `POST /threads/:id/actions/undo` (regel 737)
- `POST /threads/:id/done` (regel 744)
- `POST /threads/:id/project` (regel 752)
- `POST /threads/:id/time-entries` (regel 753)
- `POST /threads/:id/linear` (regel 754)
- `GET /threads/:id/tickets` (regel 755)
- `POST /threads/:id/read` (regel 756)
- `POST /threads/:id/unread` (regel 760)
- `POST /threads/:id/route` (regel 761)
- `POST /threads/:id/classification` (regel 762)
- `POST /threads/:id/acknowledge` (regel 764)
- `POST /threads/:id/work-items` (regel 766)
- `GET /work-items` (regel 772)
- `POST /work-items/:id/done` (regel 773)
- `GET /concepten` (regel 777)
- `GET /concepten/oud` (regel 797)
- `GET /concepten/zoek` (regel 804)
- `POST /concepten/toon` (regel 820)
- `POST /concepten/verberg` (regel 820)
- `POST /concepten/bewaar` (regel 824)
- `POST /concepten/herschrijf` (regel 824)
- `GET /drafts` (regel 831)
- `POST /drafts` (regel 832)
- `GET /drafts/:id` (regel 833)
- `PATCH /drafts/:id` (regel 834)
- `POST /drafts/:id/signature` (regel 857)
- `POST /drafts/:id/gmail` (regel 859)
- `POST /drafts/:id/discard` (regel 876)
- `GET /signatures` (regel 877)
- `POST /signatures` (regel 878)
- `PATCH /signatures/:id` (regel 879)
- `POST /attachments` (regel 880)

## `marketing/routes.mjs`

- `GET /api/marketingvideo` (regel 68)
- `GET /api/marketing` (regel 69)
- `POST /api/marketing` (regel 77)
- `GET /api/marketing/:id` (regel 90)
- `PUT /api/marketing/:id` (regel 91)
- `POST /api/marketing/:id/status` (regel 106)
- `DELETE /api/marketing/:id` (regel 127)
- `POST /api/marketing/:id/beeld` (regel 137)
- `GET /api/marketingbeeld/:id` (regel 150)
- `DELETE /api/marketingbeeld/:id` (regel 156)
- `POST /api/marketingpilaren` (regel 167)
- `PUT /api/marketingpilaren/:id` (regel 174)
- `GET /api/marketingleden` (regel 182)
- `POST /api/marketingleden` (regel 188)

## `offboarding/routes.mjs`

- `GET /api/offboarding` (regel 81)
- `POST /api/offboarding` (regel 93)

## `ontvangst/ontvangst.mjs`

- `GET /api/ontvangst` (regel 134)
- `POST /api/ontvangstbinnen` (regel 155)
- `POST /api/ontvangst/:id/ongedaan` (regel 192)
- `POST /api/ontvangst/:id/koppel` (regel 204)
- `POST /api/ontvangst/:id/weg` (regel 214)
- `GET /api/ontvangst/:id/foto` (regel 220)

## `oplevering/akkoord.mjs`

- `GET /api/oplevering/:id/uitnodigingen` (regel 110)
- `POST /api/oplevering/:id/uitnodigen` (regel 122)

## `oplevering/oplevering.mjs`

- `GET /api/oplevering/:id` (regel 301)
- `GET /api/oplevering/:id/pdf` (regel 311)
- `GET /api/projectdocrapport/:id` (regel 321)
- `PUT /api/oplevering/:id/punt` (regel 333)
- `POST /api/oplevering/:id/punten` (regel 351)
- `PUT /api/oplevering/:id` (regel 362)
- `POST /api/oplevering/:id/tekenen` (regel 374)
- `POST /api/oplevering/:id/afronden` (regel 388)
- `POST /api/oplevering/:id/heropen` (regel 395)

## `opvolgen/routes.mjs`

- `GET /api/opvolgen` (regel 38)
- `POST /api/opvolgen` (regel 65)

## `orders/orders.mjs`

- `GET /api/orders` (regel 275)
- `POST /api/orders/:id/po` (regel 351)
- `POST /api/orders/:id/project` (regel 374)
- `POST /api/orders/:id/inkooptaken` (regel 389)
- `POST /api/orderinkoop/:id/ongedaan` (regel 403)

## `pakbon/pakbon.mjs`

- `GET /api/pakbonnen` (regel 99)
- `GET /api/pakbonnen/:id` (regel 104)
- `POST /api/pakbonnen/:id` (regel 114)
- `POST /api/pakbon/:id/getekend` (regel 146)
- `GET /api/pakbon/:id/getekend` (regel 168)
- `GET /api/pakbon/:id/pdf` (regel 175)

## `profiel/routes.mjs`

- `GET /api/profiel` (regel 52)
- `GET /api/profiel/:id` (regel 53)
- `GET /api/profielen` (regel 59)
- `PUT /api/profiel` (regel 66)
- `POST /api/profielfoto` (regel 75)
- `DELETE /api/profielfoto` (regel 87)
- `DELETE /api/profielfoto/:id` (regel 88)
- `GET /api/profielfoto/:id` (regel 90)

## `regels/routes.mjs`

- `GET /api/regels` (regel 104)
- `POST /api/regels` (regel 116)

## `releases/releases.mjs`

- `GET /api/releases` (regel 18)
- `POST /api/releases` (regel 31)

## `salesapp/routes.mjs`

- `GET /api/salesapp` (regel 46)
- `POST /api/salesappdeal` (regel 80)

## `salesdb/kansen.mjs`

- `GET /api/kansen` (regel 278)
- `GET /api/kansen/:id` (regel 296)
- `POST /api/kansen` (regel 307)
- `PUT /api/kansen/:id` (regel 312)
- `POST /api/kansen/:id/contact` (regel 318)
- `POST /api/kansen/:id/actie` (regel 319)
- `POST /api/kansen/:id/notitie` (regel 320)
- `GET /api/kansklanten` (regel 332)

## `scherm/routes.mjs`

- `POST /api/scherm` (regel 72)
- `GET /api/project` (regel 85)
- `GET /api/gespreknotities` (regel 145)
- `POST /api/gespreknotities` (regel 152)

## `scope/scope.mjs`

- `GET /api/projectscope/:id` (regel 170)

## `sectie/sectie.mjs`

- `GET /api/sectie` (regel 41)

## `seizoen/routes.mjs`

- `GET /api/seizoen` (regel 55)
- `POST /api/seizoen` (regel 62)

## `stemnotitie/routes.mjs`

- `POST /api/notities/:id/stem` (regel 163)

## `strategie/routes.mjs`

- `GET /api/strategie` (regel 30)
- `POST /api/strategie` (regel 44)
- `PUT /api/strategie/:id` (regel 63)

## `team/jedag.mjs`

- `GET /api/team` (regel 163)
- `GET /api/jedag` (regel 182)
- `POST /api/jedag` (regel 191)

## `teambord/routes.mjs`

- `GET /api/teambord` (regel 159)
- `GET /api/teambordsync` (regel 178)
- `POST /api/teambord` (regel 200)

## `triage/routes.mjs`

- `GET /api/triage` (regel 7)

## `urenapp/routes.mjs`

- `POST /api/urenstuk` (regel 112)
- `GET /api/urentaken` (regel 163)
- `GET /api/urenkopie` (regel 176)
- `POST /api/urenkopie` (regel 177)
- `DELETE /api/urenstuk/:id` (regel 192)
- `GET /api/urenrapport` (regel 201)
- `POST /api/urenzeg` (regel 284)
- `GET /api/urenbij` (regel 308)
- `POST /api/urenbij` (regel 310)
- `POST /api/urenklaar` (regel 317)
- `GET /api/urenoffline` (regel 341)
- `GET /api/urenreis` (regel 342)
- `POST /api/urenreis` (regel 371)
- `POST /api/urenplek` (regel 413)
- `GET /api/urenpush` (regel 430)
- `POST /api/urenpush` (regel 436)

## `urenmcp/limieten.mjs`

- `GET /api/mcplimiet/:id` (regel 22)
- `PUT /api/mcplimiet/:id` (regel 29)

## `urenmcp/mcp.mjs`

- `PUT /api/projectstappen/:id` (regel 581)
- `POST /api/projectstappen/:id/opmerkingen` (regel 664)

## `vandaag/doorzet.mjs`

- `POST /api/doorzetten` (regel 97)

## `vandaag/open.mjs`

- `GET /api/open` (regel 692)
- `POST /api/open` (regel 713)

## `vandaag/takenlijst.mjs`

- `GET /api/takenlijst` (regel 57)
- `POST /api/takenlijst` (regel 64)

## `vandaag/todo.mjs`

- `GET /api/todo` (regel 83)
- `POST /api/todo` (regel 116)

## `verbouwing/routes.mjs`

- `GET /api/verbouwing` (regel 64)
- `POST /api/verbouwing` (regel 80)

## `verlof/routes.mjs`

- `GET /api/verlof` (regel 172)
- `POST /api/verlof` (regel 197)
- `POST /api/verlof/:id` (regel 220)

## `volgende/volgende.mjs`

- `GET /api/volgende` (regel 27)

## `voortgang/routes.mjs`

- `GET /api/voortgang/:id` (regel 155)
- `PUT /api/voortgang/:id/bron` (regel 162)
- `POST /api/voortgang/:id/bijwerken` (regel 184)
- `POST /api/voortgang/:id/status` (regel 196)

## `vraagdzt/vraag.mjs`

- `POST /api/vraagdzt` (regel 112)
- `POST /api/vraagdzt/:id/ai` (regel 130)
- `POST /api/vraagdztduim` (regel 149)
- `GET /api/vraagdztregels` (regel 162)
- `POST /api/vraagdztregel` (regel 178)
- `GET /api/vraagdztboom` (regel 191)
- `GET /api/werk/:id/weten` (regel 204)

## `webaanvraag/aanvraag.mjs`

- `POST /api/webaanvraag` (regel 106)

## `webofferte/link.mjs`

- `POST /api/offertes/:id/links` (regel 90)
- `POST /api/offertelinks/:id/intrek` (regel 101)

## `webofferte/webofferte.mjs`

- `POST /api/offertes/:id/web` (regel 253)
- `POST /api/offertes/:id/webupload` (regel 258)
- `POST /api/webuploads/:id/publiceer` (regel 270)
- `POST /api/offertes/:id/webantwoord` (regel 284)
- `POST /api/offertes/:id/meekijker` (regel 304)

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

## `werknemers/routes.mjs`

- `GET /api/werknemers` (regel 92)

## `wieiswaar/routes.mjs`

- `GET /api/wieiswaar` (regel 102)

## `wispr/lezer.mjs`

- `GET /api/wisprkoppel` (regel 168)
- `GET /api/wisprterug` (regel 173)

## `zoek/zoek.mjs`

- `GET /api/zoek` (regel 214)
