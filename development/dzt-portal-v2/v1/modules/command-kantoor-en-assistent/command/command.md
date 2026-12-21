# Module: Command

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Command (eerder DZT Uren, sinds 14 oktober 2026 DZT Command) is de pagina op `/` van `app.dztechnologies.dev` (en het oude adres
`uren.dztechnologies.dev`) met een eigen menu, een router op het adres (`#naam/arg`), een lokale kopie met wachtrij voor werken zonder
verbinding en een servicewerker voor de schil en push (`index.html`, `app.js`, `sw.js`). De eigenaar begint op het startscherm Open
(`#vandaag`) met voorstellen, een momentkaart per moment van de dag en een autostand onderweg; de logica daarvan staat in `jedag.js`
(sinds 21 december 2026 module vandaag-en-dag).
Sinds 19 december 2026 stuurt Command elk scherm met een eigen plek naar het portaal (`portal.dztechnologies.dev`) en draait de rest daar
als module op `/command`, alleen voor de eigenaar (`app.js:109-160`, `server.mjs:1587`). Bijna alle schermen in `app.js` horen bij een
andere module; deze module beschrijft het geraamte.

## Afbakening en bestanden

Erbij: de pagina en haar opbouw, het menu en de tellers, de router en de standaardschermen, Alles, Hulp, de vensters, het thema,
Instellingen als raamwerk met de tabbladen Persoonlijk en Schakelaars, uitloggen, het doorsturen naar het portaal, de verzoeklaag `api()`,
de lokale kopie, de wachtrij, synchroniseren, klaarzetten, de netbalk, de start, de servicewerker (schil, push, delen) en het startscherm
van de eigenaar: het tekenen en afhandelen in `app.js`. Sinds 21 december 2026 ook het manifest voor het beginscherm (`manifest.json`).

Niet erbij: de inhoud van de schermen in `app.js` (zie de tabel hieronder en [koppelingen](koppelingen.md)), het gedeelde menu en de
helpers `h`, `vul` en `toast` (`dzt-schil.js`, module schil), de routes op de server
(andere modules), het gesprek met Chief en het scherm-kanaal (module assistent-en-gesprek), Open als lijst (module vandaag-en-dag),
de rekenregels van het startscherm in `jedag.js` (sinds 21 december 2026 module vandaag-en-dag; Command laadt het in `index.html:1877`);
de toets van de werklijst-logica in `mailweergave.js`, `werklijst-toets.mjs` (sinds 21 december 2026 module mail-kern).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `index.html` | De pagina: kop, zijbalk, lade, onderbalk, vensters, alle opmaak van Command en de volgorde van de scripts | 1888 |
| `app.js` | Geraamte van Command plus de schermen van bijna elke module | 10624 (deel) |
| `sw.js` | Servicewerker: schil zonder verbinding, push, delen naar Content | 132 |
| `manifest.json` | Manifest voor het beginscherm: naam, startadres, kleuren en iconen | 31 |
| `server.mjs` | `STATISCH` voor `/`, `/app.js`, `/jedag.js`, `/sw.js`, `/manifest.json` en de iconen; `/command` op het portaal; de sloten | 2411 (deel) |
| `toets.mjs` | De toetsen van `sw.js`, `api()`, het manifest en de scriptvolgorde | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: geen eigen route. `server.mjs:1187-1202` (de paden van de schil),
`server.mjs:1257-1258`, `server.mjs:1404`, `server.mjs:1550`, `server.mjs:1587` (Command op het portaal), `server.mjs:1589` (stagiair).
Geen achtergrondtaak.

Gelezen, helemaal: `jedag.js` (voor 21 december 2026; nu module vandaag-en-dag), `sw.js`, `manifest.json`, `app.js:1-660`, `app.js:3120-3200`, `app.js:5080-5390`, `app.js:6370-6520`, `app.js:6955-7660`;
de koppen van `index.html` (regels 1-5, de commentaarregels van de opmaak, 1849-1888); van `werklijst-toets.mjs` (nu module mail-kern) de kop en de
blokkoppen. Gelezen, deels: `app.js:3918-4002` (scherm-kanaal), de definities van alle schermfuncties in `app.js` (alleen de regel waar
ze beginnen); `server.mjs:268`, `1185-1215`, `1250-1300`, `1330-1360`, `1393-1420`, `1528-1534`, `1550`, `1584-1606`; `toets.mjs:2560-2675`, `2988-3040`;
`vandaag/toets.mjs` (de blokkoppen 497, 1000, 1300, 1450, 1503, 1583); `portaal/toets.mjs:36-42`; `CLAUDE.md:577-608`, `997-1004`,
`1577-1600`, `3871-3885`; `docs/command-naar-portaal-19dec.md`.

Niet gelezen: de inhoud van de schermfuncties in `app.js` (horen bij andere modules), `praatBlok` en `assistent` (`app.js:6520-6957`),
`toonVandaag` (`app.js:7834-8404`), `dzt-schil.js`, `zoek/scherm.js`, `locatie/scherm.js`, `docs/onderzoek-offline.md`,
`docs/ontwerp-je-dag.md`.

### De schermen in `app.js` en hun module

Elk scherm staat in `SCHERMEN` (`app.js:368`); `financien` en `offboarding` zetten zichzelf erbij (`financien/scherm.js:239`,
`offboarding/scherm.js:181`).

| Adres | Functie en vindplaats | Module |
|---|---|---|
| `#vandaag` | `toonHome`, `app.js:7309` | command (startscherm, [CMD-30](functionaliteiten/startscherm/cmd-30-het-startscherm-open-van-de-eigenaar.md)); de lijst Open erin is vandaag-en-dag |
| `#open` | `toonOpen`, `app.js:7659` | vandaag-en-dag |
| `#alles` | `toonAlles`, `app.js:577` | command ([CMD-06](functionaliteiten/opbouw-en-navigatie/cmd-06-alles-elk-scherm-op-een-plek.md)) |
| `#instellingen` | `toonInstellingen`, `app.js:3137` | command (raamwerk); de tabbladen zie [CMD-16](functionaliteiten/instellingen/cmd-16-instellingen-met-tabbladen.md) |
| `#dagbeeld` | `toonDagbeeld`, `app.js:3628` | vandaag-en-dag |
| `#jedag` | `toonJeDag`, `app.js:1305` | profiel-en-team |
| `#team` | `toonTeam`, `app.js:1499` | profiel-en-team |
| `#qr` | `toonQr`, `app.js:3855` | vandaag-en-dag |
| `#scherm` | `toonScherm`, `app.js:3993` | assistent-en-gesprek |
| `#concepten` | `toonStapel`, `app.js:4627` | mail-weging-en-concepten |
| `#concept` | `toonConcept`, `app.js:4446` | mail-weging-en-concepten |
| `#mail` | `toonMail`, `app.js:3457` | mail-kern |
| `#werk` | `toonWerk`, `app.js:6164` | mail-kern |
| `#relatie` | `toonRelatie`, `app.js:6281` | mail-kern |
| `#gesprek` | `toonGesprek`, `app.js:4079` | mail-kern |
| `#regels` | `toonRegels`, `app.js:3063` | mail-kern |
| `#kantoor` | `toonKantoor`, `app.js:10340` | kantoor-motor |
| `#ketens` | `toonKetens`, `app.js:8508` | regels-en-ketens |
| `#triage` | `toonTriage`, `app.js:8541` | service |
| `#opvolgen` | `toonOpvolgen`, `app.js:8565` | kansen |
| `#klanten`, `#klant` | `toonKlanten`, `app.js:8852`; `toonKlant`, `app.js:8891` | klanten |
| `#notities`, `#notitie`, `#voorbereiden` | `toonNotities`, `app.js:2057`; `toonNotitie`, `app.js:2124`; `toonVoorbereiden`, `app.js:2498` | notities |
| `#uren`, `#beoordelen`, `#tarieven`, `#overzicht` | `toonUren`, `app.js:656`; `toonBeoordelen`, `app.js:1587`; `toonTarieven`, `app.js:1607`; `toonOverzicht`, `app.js:1653` | uren |
| `#ritten`, `#ritnalopen` | `toonRitten`, `toonRitNalopen`, `app.js:1961-1962` (`ritten/schermen.js`) | ritten-en-reiskosten |
| `#offertes`, `#offerte`, `#calculatie` | `sales/schermen.js:294`, `:725`, `:641` | offertes |
| `#producten` | `toonProducten`, `app.js:2624` | offertes |
| `#orders` | `toonOrders`, `app.js:2528` (`orders/scherm.js`) | orders-en-po |
| `#facturen`, `#factuur`, `#geld` | `sales/schermen.js:1477`, `:1045` | facturen |
| `#inkoop` | `sales/schermen.js:1701` | inkoop |
| `#beheer` | `toonBeheer`, `app.js:2851` | identiteit (accounts) en klanten (stamdata) `[onbekend]` welke van de twee het scherm draagt |
| `#koppelingen` | `toonKoppelingen`, `app.js:3031` | geheimen-en-koppelingen |
| `#fit`, `#groei`, `#verbouwing`, `#financien` | `app.js:9815`, `9710`, `9309`; `financien/scherm.js` | prive |
| `#offboarding` | `offboarding/scherm.js` | hr-en-offboarding |
| (geen adres) | `toonVandaag`, `app.js:7834`: staat in het bestand, wordt niet getoond (`app.js:366-367`) | vandaag-en-dag |

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar: `cc.eigenaar` en een vast e-mailadres (namen niet overgenomen) | Open als menu-item en beginscherm, Alles, Orders, de tabbladen Schakelaars, AI en automatisering en Linear-triage, de tellers zonder Mail, het scherm-kanaal, het onderdeel Onderweg in Persoonlijk; op app. altijd door naar het portaal | `app.js:3124`, `app.js:240`, `app.js:245`, `app.js:3131-3135`, `app.js:340`, `app.js:3929`, `app.js:3156`, `app.js:132` |
| `cc.eigenaar` zonder dat e-mailadres | Begint op `#vandaag` (het startscherm), zonder Open in het menu | `app.js:383`, `app.js:240` |
| Ieder ander | Begint op `#jedag` | `app.js:383` |
| Rechten per menu-item | `uur.eigen`, `rit.eigen`, `decl.eigen` (Uren); `factuur.lezen` (Facturen); `mail.gebruiken` (Mail, Concepten); `offerte.lezen`; `rit.overzicht`; `notitie.schrijven`; `mail.beheer` met eigenaar (Mailregels); `uur.goedkeuren` (Beoordelen); `rapport.alle`; `geld.lezen`; `learning.leren`; vlaggen op `/api/ik` (`watchtower`, `opvolgen`, `fit`, `groei`, `financien`, `offboarding`, `learning`) | `app.js:240-258` |
| Rechten per tabblad van Instellingen | `beheer.accounts`, `beheer.stamdata` of `beheer.bedrijf`; `tarief.lezen`; `product.lezen`; `koppeling.beheer` | `app.js:3126-3135` |
| Wie met een eigen Google-sessie werkt | De knop Uitloggen | `app.js:321` |
| De stagiair op `app.dztechnologies.dev` | Alleen de paden van de schil (`STATISCH`) en `stagiairMag` | `server.mjs:1589` |
| Op het portaal | `/command`, de schil en de API komen voorbij het eerste slot; daarna laat het tweede slot alleen de eigenaar (of een leesrecht uit `portaalLeesMag`) door | `server.mjs:1404`, `server.mjs:1550`, `server.mjs:1587` |

Of er in productie meer accounts met `cc.eigenaar` zijn, is `[onbekend]`.

## Functionaliteiten

Meer dan dertig: daarom in vijf groepen in `functionaliteiten/`: `opbouw-en-navigatie/`, `portaal/`, `instellingen/`,
`server-en-offline/` en `startscherm/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| CMD-01 | De pagina van Command | aan | [cmd-01](functionaliteiten/opbouw-en-navigatie/cmd-01-de-pagina-van-command.md) |
| CMD-02 | Het menu per rol | aan; op het portaal ingekort | [cmd-02](functionaliteiten/opbouw-en-navigatie/cmd-02-het-menu-per-rol.md) |
| CMD-03 | Tellers van wat openstaat | aan | [cmd-03](functionaliteiten/opbouw-en-navigatie/cmd-03-tellers-van-wat-openstaat.md) |
| CMD-04 | Navigeren op het adres | aan | [cmd-04](functionaliteiten/opbouw-en-navigatie/cmd-04-navigeren-op-het-adres.md) |
| CMD-05 | Het beginscherm per rol | aan | [cmd-05](functionaliteiten/opbouw-en-navigatie/cmd-05-het-beginscherm-per-rol.md) |
| CMD-06 | Alles: elk scherm op één plek | aan; op het portaal doorgestuurd | [cmd-06](functionaliteiten/opbouw-en-navigatie/cmd-06-alles-elk-scherm-op-een-plek.md) |
| CMD-07 | Hulp en uitleg | aan | [cmd-07](functionaliteiten/opbouw-en-navigatie/cmd-07-hulp-en-uitleg.md) |
| CMD-08 | Vensters, bevestigen en vragen | aan | [cmd-08](functionaliteiten/opbouw-en-navigatie/cmd-08-vensters-bevestigen-en-vragen.md) |
| CMD-09 | Zoeken in een keuzelijst | aan | [cmd-09](functionaliteiten/opbouw-en-navigatie/cmd-09-zoeken-in-een-keuzelijst.md) |
| CMD-10 | Licht en donker | aan | [cmd-10](functionaliteiten/opbouw-en-navigatie/cmd-10-licht-en-donker.md) |
| CMD-11 | Uitloggen op dit toestel | aan, alleen met een eigen Google-sessie | [cmd-11](functionaliteiten/opbouw-en-navigatie/cmd-11-uitloggen-op-dit-toestel.md) |
| CMD-12 | Schermen doorsturen naar hun plek in het portaal | aan op het portaal | [cmd-12](functionaliteiten/portaal/cmd-12-schermen-doorsturen-naar-het-portaal.md) |
| CMD-13 | Van app. naar het portaal bij de start | aan | [cmd-13](functionaliteiten/portaal/cmd-13-van-app-naar-het-portaal-bij-de-start.md) |
| CMD-14 | Command als module op `/command` | aan, alleen de eigenaar | [cmd-14](functionaliteiten/portaal/cmd-14-command-als-module-op-command.md) |
| CMD-15 | Het oude adres uren. naar app. | aan | [cmd-15](functionaliteiten/portaal/cmd-15-het-oude-adres-uren-naar-app.md) |
| CMD-16 | Instellingen met tabbladen | aan | [cmd-16](functionaliteiten/instellingen/cmd-16-instellingen-met-tabbladen.md) |
| CMD-17 | Persoonlijk: weergave, onderweg en agenda | aan | [cmd-17](functionaliteiten/instellingen/cmd-17-persoonlijk-weergave-onderweg-en-agenda.md) |
| CMD-18 | Schakelaars lezen | aan, alleen de eigenaar | [cmd-18](functionaliteiten/instellingen/cmd-18-schakelaars-lezen.md) |
| CMD-19 | Verzoeken naar de server | aan | [cmd-19](functionaliteiten/server-en-offline/cmd-19-verzoeken-naar-de-server.md) |
| CMD-20 | Snelle start en wie er kijkt | aan | [cmd-20](functionaliteiten/server-en-offline/cmd-20-snelle-start-en-wie-er-kijkt.md) |
| CMD-21 | Lokale kopie per gebruiker | aan op app.; uit op het portaal | [cmd-21](functionaliteiten/server-en-offline/cmd-21-lokale-kopie-per-gebruiker.md) |
| CMD-22 | Lezen zonder verbinding | aan op app. | [cmd-22](functionaliteiten/server-en-offline/cmd-22-lezen-zonder-verbinding.md) |
| CMD-23 | Wachtrij voor wijzigingen | aan op app. | [cmd-23](functionaliteiten/server-en-offline/cmd-23-wachtrij-voor-wijzigingen.md) |
| CMD-24 | Synchroniseren en Niet verwerkt | aan op app. | [cmd-24](functionaliteiten/server-en-offline/cmd-24-synchroniseren-en-niet-verwerkt.md) |
| CMD-25 | De netbalk en opnieuw aanmelden | aan | [cmd-25](functionaliteiten/server-en-offline/cmd-25-de-netbalk-en-opnieuw-aanmelden.md) |
| CMD-26 | Klaarzetten voor onderweg | aan op app. | [cmd-26](functionaliteiten/server-en-offline/cmd-26-klaarzetten-voor-onderweg.md) |
| CMD-27 | Servicewerker: de schil zonder verbinding | aan op app.; niet geregistreerd op het portaal | [cmd-27](functionaliteiten/server-en-offline/cmd-27-servicewerker-de-schil-zonder-verbinding.md) |
| CMD-28 | Pushmeldingen tonen en openen | aan | [cmd-28](functionaliteiten/server-en-offline/cmd-28-pushmeldingen-tonen-en-openen.md) |
| CMD-29 | Delen naar DZT Content via de servicewerker | aan | [cmd-29](functionaliteiten/server-en-offline/cmd-29-delen-naar-content-via-de-servicewerker.md) |
| CMD-30 | Het startscherm Open van de eigenaar | aan op app.; op het portaal doorgestuurd naar Home | [cmd-30](functionaliteiten/startscherm/cmd-30-het-startscherm-open-van-de-eigenaar.md) |
| CMD-31 | Voorstellen op het startscherm | aan | [cmd-31](functionaliteiten/startscherm/cmd-31-voorstellen-op-het-startscherm.md) |
| CMD-32 | Een voorstel afhandelen | aan | [cmd-32](functionaliteiten/startscherm/cmd-32-een-voorstel-afhandelen.md) |
| CMD-33 | De momentkaart: de opening per moment | aan | [cmd-33](functionaliteiten/startscherm/cmd-33-de-momentkaart-de-opening-per-moment.md) |
| CMD-34 | Het dagplan en de voorbereiding op locatie | aan | [cmd-34](functionaliteiten/startscherm/cmd-34-het-dagplan-en-de-voorbereiding-op-locatie.md) |
| CMD-35 | Het weekbericht en de bundel | aan | [cmd-35](functionaliteiten/startscherm/cmd-35-het-weekbericht-en-de-bundel.md) |
| CMD-36 | Een meeting vooraf en na afloop | aan; Notities en Maak todo's uit beeld | [cmd-36](functionaliteiten/startscherm/cmd-36-een-meeting-vooraf-en-na-afloop.md) |
| CMD-37 | Afronden en vertrekken | aan | [cmd-37](functionaliteiten/startscherm/cmd-37-afronden-en-vertrekken.md) |
| CMD-38 | De autostand | aan; Praat uit beeld | [cmd-38](functionaliteiten/startscherm/cmd-38-de-autostand.md) |
| CMD-39 | Volg mijn rit | aan | [cmd-39](functionaliteiten/startscherm/cmd-39-volg-mijn-rit.md) |
| CMD-40 | Naar huis | aan | [cmd-40](functionaliteiten/startscherm/cmd-40-naar-huis.md) |
| CMD-41 | Flitsmeister bij vertrek | aan, alleen Android | [cmd-41](functionaliteiten/startscherm/cmd-41-flitsmeister-bij-vertrek.md) |
| CMD-42 | De korte opening op Je dag | verplaatst naar VND-66 | [cmd-42](functionaliteiten/startscherm/cmd-42-de-korte-opening.md) |
| CMD-43 | Je dag-kaart: samenvatting, Let op en Misschien vergeten | verplaatst naar VND-60 | [cmd-43](functionaliteiten/startscherm/cmd-43-je-dag-kaart.md) |
| CMD-44 | Spraak verbeteren | verplaatst naar VND-67 | [cmd-44](functionaliteiten/startscherm/cmd-44-spraak-verbeteren.md) |
| CMD-45 | Het gesprek op het startscherm filteren | uit beeld (`GEEN_CHAT`) | [cmd-45](functionaliteiten/startscherm/cmd-45-het-gesprek-op-het-startscherm-filteren.md) |
| CMD-46 | Command op het beginscherm van het toestel | aan | [cmd-46](functionaliteiten/opbouw-en-navigatie/cmd-46-command-op-het-beginscherm-van-het-toestel.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen `achtergrondtaken.md`: de module start geen taak op de server; wat op een klok loopt, draait in de browser en staat in
[flags-en-instellingen.md](flags-en-instellingen.md).

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `manifest.json` | `schil` | 0 | 1 |

Beschreven op 21 december 2026 in CMD-46.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `werklijst-toets.mjs` | `mail-kern` | 0 | 1 |

**`jedag.js` naar vandaag-en-dag:** besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude): `jedag.js` gaat van deze module naar de module vandaag-en-dag. Het bestand wordt gebruikt door Command (`app.js`, `index.html`, `sw.js`) en door de server van vandaag-en-dag (`vandaag/moment.mjs`, `vandaag/open.mjs`); de toetsen staan in `vandaag/`. De toewijzing in `scripts/indeling.py` is aangepast. CMD-42, CMD-43 en CMD-44 gingen alleen over `jedag.js`: hun oude beschrijving is weggehaald en ze verwijzen nu naar VND-66, VND-60 en VND-67. CMD-30 tot en met CMD-41 en CMD-45 beschrijven het startscherm van Command, dat `jedag.js` gebruikt; ze blijven staan en verwijzen naar de beschrijving in vandaag-en-dag (VND-61 tot en met VND-65). CMD-01 noemt dat Command het bestand laadt.
