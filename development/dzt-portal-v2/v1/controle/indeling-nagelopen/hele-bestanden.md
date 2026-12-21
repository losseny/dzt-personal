# Indeling nagelopen: hele bestanden bij een andere module

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Soort B, 29 meldingen over 22 bestanden of groepen** (een aantal is door twee schrijvers gemeld).

**Hoe nagelopen:** per bestand is met `scripts/gebruik.py` bepaald welke bestanden het gebruiken en wat het zelf gebruikt, per module van de indeling. De uitkomst per bestand staat in [gebruik-per-bestand.md](gebruik-per-bestand.md). De bestanden zelf zijn door Claude niet gelezen; het oordeel leunt op het gebruik en op wat de schrijver meldde.

**Stand:** de verplaatsingen onder "Overnemen" zijn besloten en doorgevoerd (besluit Losseny, 21 december 2026: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*; zie [doorgevoerd.md](doorgevoerd.md)); de rest is nog niet besloten. De voorstellen van Claude van 21 december 2026: overnemen: 11; besluit nodig: 7; niet overnemen: 4.

## Overnemen

| Bestand | Staat nu bij | Gemeld als | Wat de code laat zien |
|---|---|---|---|
| `werklijst-toets.mjs` | `command` | `mail-kern` | Het bestand importeert alleen `mailweergave.js` (mail-kern). |
| `foto_verklein.py` | `notities` | `offertes` | Alleen `producten.mjs` (offertes) noemt het bestand. Twee schrijvers meldden dit los van elkaar. |
| `manifest.json` | `schil` | `command` | Alleen `index.html` en `sw.js` van Command gebruiken het, naast de regel in `server.mjs` die het serveert. |
| `werk/werk.webmanifest` | `service` | `werk-scherm` | Gebruikt door `werk/scherm.js`, `werk/sw.js` en `werk/werk.html` (werk-scherm). |
| `mail/cc-dagzin.js` | `mail-kern` | `mail-weging-en-concepten` | Alleen `mail/acties.mjs` (mail-weging-en-concepten) importeert het. Het gebruikt zelf `mail/cc-datum.js`; dat bestand gaat dan mee of blijft als koppeling `[besluit nodig]`. |
| `klanten/inkoop.mjs` | `klanten` | `orders-en-po` | Drie bestanden van orders-en-po gebruiken het, tegen één van klanten. |
| `werk/engineering.mjs` | `projecten` | `project-documenten` | Geen bestand van projecten gebruikt het; wel `werk/projectdoc.mjs` (project-documenten) en twee bestanden van project-uitvoering. Twee schrijvers meldden dit. |
| `werk/dubbel.mjs` | `service` | `projecten` | Geen bestand van service gebruikt het. Gebruikers: klanten (2), offertes (1), server (1) en projecten (1). De schrijvers noemen projecten of klanten; op het aantal gebruikers is klanten ook te verdedigen `[besluit nodig]`. |
| `werk/partner.mjs`, `werk/toets-partner.mjs` | `service` | `projecten` | `werk/partner.mjs` wordt door projecten (2), project-uitvoering (1), project-documenten (1) en service (1) gebruikt. De toets volgt het bestand. |
| `werk/overleg.mjs` | `projecten` | `service` | Geen bestand van projecten gebruikt het; `werk/routes.mjs` (service) biedt het aan en het gebruikt zelf drie bestanden van service. De schrijver van projecten meldde het zelf als twijfel. |
| `werk/toets-klantoverzicht.mjs` | `service` | `projecten` | De schrijver van service las het: het toetst de tekst voor de klant op de projectpagina. Het bestand importeert niets; door Claude niet gelezen `[niet nagekeken in de code]`. |

## Besluit nodig

| Bestand | Staat nu bij | Gemeld als | Wat de code laat zien |
|---|---|---|---|
| `werk/aanvulling.mjs`, `werk/toets-template.mjs` | `service` | `projecten` | Beide schrijvers zeggen projecten (Vul aan met AI op de projectpagina). De code laat meer gebruik in service zien: `werk/routes.mjs`, `werk/troubleshoot.mjs` en `werk/uitleg.mjs`, tegen `werk/projecten.mjs`. |
| `voorstel-toets.mjs` | `offertes` | `mail-weging-en-concepten` | Het is een toets die `mail/concepten-ai.mjs`, `kantoor/motor.mjs`, `mcp-tools.mjs` en `mailweergave.js` importeert. Bij offertes hoort het niet; of het bij mail-weging-en-concepten, kantoor-motor of assistent-en-gesprek hoort, volgt niet uit de imports. |
| `jedag.js` | `command` | `vandaag-en-dag` | Gebruikt door Command (`app.js`, `index.html`, `sw.js`) en door de server van vandaag-en-dag (`vandaag/moment.mjs`, `vandaag/open.mjs`); de toetsen staan in `vandaag/`. De schrijver van command meldde het zelf als twijfel. |
| `kantoor/vraag.mjs`, `kantoor/dzt-voor-het-team.md` | `kantoor-motor` | `assistent-en-gesprek` | De schrijver meldt dat `vraagdzt/` (assistent-en-gesprek) dit sinds migratie 1344 vervangt. De code: alleen `server.mjs` gebruikt `kantoor/vraag.mjs`; het gebruikt zelf bestanden van learning en kantoor-motor. Of het oude en het nieuwe Vraag DZT bij elkaar beschreven moeten worden, is een keuze. |
| `kantoor/dashboardkeuze.mjs`, `kantoor/toets-dashboardkeuze.mjs` | `kantoor-hulp` | `home` | Het scherm `kies/` staat bij home en de route en tabel bij kantoor-hulp. Alleen `server.mjs` gebruikt de route. Scherm en route bij elkaar zetten kan in beide richtingen. |
| `mail/offertewijziging.mjs` | `mail-naar-werk` | `mail-weging-en-concepten` | Gebruikt door kantoor-motor, mail-weging-en-concepten en mail-naar-werk (elk één bestand); het gebruikt zelf drie bestanden van mail-weging-en-concepten en twee van kantoor-hulp. |
| `vandaag/takenlijst.mjs`, `vandaag/tekst.html`, `vandaag/tekst.js` | `vandaag-en-dag` | `werk of schil-en-home` | Alleen `server.mjs` gebruikt ze. De schrijver noemt dat de takenlijst aan Mijn werk hangt; dat is door Claude niet nagekeken in de code. |

## Niet overnemen

| Bestand | Staat nu bij | Gemeld als | Wat de code laat zien |
|---|---|---|---|
| `licentie/` (de hele map) | `project-uitvoering` | `sales` | De melding zegt dat het overzicht alleen voor de eigenaar op `/sales#licenties` staat. De map zelf is per project (licenties en Care Plus per klant en project) en is zo beschreven. Het scherm in `sales/sales.js` is een deel van een gedeeld bestand (zie [delen-van-gedeelde-bestanden.md](delen-van-gedeelde-bestanden.md)). |
| `sleutel-harvest.mjs` | `geheimen-en-koppelingen` | `harvest-en-overstap` | Het gebruikt alleen `geheimen.mjs` en is een sleutelscript zoals de andere twaalf. Die staan bij elkaar in geheimen-en-koppelingen; de koppeling staat in `koppelingen.md` van harvest-en-overstap. |
| `sleutel-openai.mjs` | `geheimen-en-koppelingen` | `marketing-en-content` | Zelfde reden als `sleutel-harvest.mjs`. |
| `kantoor/feedback-werk.mjs` | `kantoor-hulp` | `samenwerking` | Het gebruikt `kantoor/feedback-claude.mjs` (kantoor-hulp) en hangt aan de feedbackronde. De schrijver meldde het zelf als "mogelijk". |

## Gevolg van overnemen

Een verplaatsing in `scripts/indeling.py` verandert alleen de toewijzing. De modules beschrijven het bestand nu waar het stond: bij overnemen moet de beschrijving mee verhuizen of in de ontvangende module opnieuw worden geschreven. Dat is ook na het doorvoeren op 21 december 2026 niet gedaan; welke bestanden in hun nieuwe module nog niet beschreven zijn, staat in [doorgevoerd.md](doorgevoerd.md).

## De meldingen, letterlijk

### Gemeld door `assistent-en-gesprek`

- voorstel-toets.mjs: toetst de koppeling als agent bij voorstellen. Het bestand hoort bij mail-weging-en-concepten en is hier alleen genoemd in toetsen.md.

### Gemeld door `command`

- werklijst-toets.mjs: toetst de werklijst-logica in mailweergave.js en hoort bij mail-kern
- jedag.js: hoort mogelijk bij vandaag-en-dag. De toetsen staan in vandaag/ en Je dag (#dagbeeld) gebruikt jeDag.kortOpening en jeDag.dagPlan (app.js:3623, app.js:3684). Ik heb het hier beschreven omdat het startscherm van Command het vooral gebruikt

### Gemeld door `harvest-en-overstap`

- sleutel-harvest.mjs: staat bij geheimen-en-koppelingen; het is alleen de Harvest-sleutel voor deze import en past ook bij harvest-en-overstap (hier alleen in koppelingen.md)

### Gemeld door `home`

- kies/: het scherm staat bij home, de route en tabel erachter (kantoor/dashboardkeuze.mjs, dashboard_keuze, kantoor/toets-dashboardkeuze.mjs) bij kantoor-hulp

### Gemeld door `kantoor-hulp`

- kantoor/feedback-werk.mjs: voegt samen in de productiebranch en herstart de dienst; past mogelijk beter bij samenwerking (uitrollen en releases), al hangt het aan de feedbackronde. Beschreven als KTH-33.

### Gemeld door `kantoor-motor`

- kantoor/vraag.mjs en kantoor/dzt-voor-het-team.md (Vraag DZT van oktober): horen bij assistent-en-gesprek, waar vraagdzt/ hem sinds migratie 1344 vervangt

### Gemeld door `klanten`

- klanten/inkoop.mjs: de inkoopstatus uit Linear of werkitem; wordt ook gebruikt door orders/, ontvangst/, inkooporder/ en scherm/. Hoort volgens mij bij orders-en-po (ORD) of project-uitvoering (PUI); hier beschreven als KLA-07 omdat het op het profiel staat

### Gemeld door `mail-kern`

- mail/cc-dagzin.js: wordt alleen gebruikt door mail/acties.mjs; hoort bij mail-weging-en-concepten

### Gemeld door `mail-naar-werk`

- mail/offertewijziging.mjs: maakt concepten en wordt aangeroepen door mail/acties.mjs en kantoor/motor.mjs; past ook bij mail-weging-en-concepten (concepten) of bij het Kantoor; hier beschreven als MLN-34 tot en met MLN-36

### Gemeld door `marketing-en-content`

- sleutel-openai.mjs (hoofdmap): bewaart de OpenAI-sleutel alleen voor de Content Hub (sleutel-openai.mjs:1); hoort inhoudelijk bij marketing-en-content, alleen in koppelingen.md genoemd

### Gemeld door `notities`

- foto_verklein.py: hoort bij offertes (alleen aangeroepen door producten.mjs:215-218 voor productfoto's en tekeningen; foto_verklein.py:3-7)

### Gemeld door `offertes`

- foto_verklein.py staat bij notities, maar volgens de kop is het voor productfoto's en tekeningen van offertes; producten.mjs:218 roept het aan

### Gemeld door `project-documenten`

- werk/engineering.mjs: valt onder projecten, maar al zijn routes (kabels, inlezen, xlsx, tekeningen-PDF) staan in werk/projectdoc.mjs; het wordt verder alleen gebruikt door scope/scope.mjs en voortgang/routes.mjs. Mogelijk hoort het bij project-documenten

### Gemeld door `project-uitvoering`

- Het licentieoverzicht en de hand-invoer (GET/POST /api/licenties) zijn alleen voor de eigenaar op /sales#licenties (sales/sales.js); mogelijk eerder Sales dan project-uitvoering, ter beoordeling

### Gemeld door `projecten`

- werk/engineering.mjs: geen routes, alleen een rekenkern die werk/projectdoc.mjs gebruikt (plus leesXlsx voor scope/ en voortgang/); hoort bij project-documenten.
- werk/aanvulling.mjs (nu bij service): de prompt en keuring van Vul aan met AI op de projectpagina; hoort bij projecten. Service gebruikt er alleen verbodenVan en maskeer uit.
- werk/dubbel.mjs (nu bij service): geenDubbel en voegSamen voor projecten (ook klanten samenvoegen); hoort bij projecten, of deels bij klanten.
- werk/partner.mjs (nu bij service): de partnerkoppeling per project; hoort bij projecten.
- werk/overleg.mjs: Vraag update en de overdracht gelden ook voor tickets. Ze worden aangeboden via werk/routes.mjs en de CLAUDE.md-sectie staat onder Service. Het past mogelijk beter bij service; ik heb het hier volledig beschreven zoals de opdracht vraagt.

### Gemeld door `schil`

- manifest.json is alleen het manifest van Command (name 'DZT Command', gekoppeld in index.html:3); hoort inhoudelijk bij de module command. Hier kort beschreven als SCH-40

### Gemeld door `service`

- werk/aanvulling.mjs: Vul aan met AI van de projectpagina; hoort bij projecten. Service gebruikt alleen verbodenVan en maskeer
- werk/dubbel.mjs: projecten en klanten samenvoegen (geenDubbel, voegSamen, voegKlantenSamen); hoort bij projecten of klanten
- werk/partner.mjs: de rol partner bij projecten; hoort bij projecten (Service gebruikt alleen isPartnerRol)
- werk/toets-template.mjs: projecttemplates en Vul aan met AI; hoort bij projecten
- werk/toets-partner.mjs: de rol partner; hoort bij projecten
- werk/toets-klantoverzicht.mjs: de tekst voor de klant op de projectpagina in scherm.js; hoort bij projecten

### Gemeld door `vandaag-en-dag`

- vandaag/takenlijst.mjs, vandaag/tekst.html en vandaag/tekst.js: de takenlijst is voor iedereen met werk.gebruiken of werk.eigen en hangt aan Mijn werk en het portaalicoon; past mogelijk beter bij werk of schil-en-home

### Gemeld door `werk-scherm`

- werk/werk.webmanifest: in de indeling bij service, hoort bij werk-scherm (de servicewerker, de start, installeren en Delen naar DZT van de schil hangen ervan af; werk/sw.js:12, werk/toets-offline.mjs:195-198)
