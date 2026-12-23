# Overzicht van de mail van 17 december 2026 (avond) tot en met maandag 21 december 2026

- **Wat het is:** de werkmail van donderdag 17 december 2026, 21:13 (het vorige overzicht: [mail-overzicht-2026-12-17.md](mail-overzicht-2026-12-17.md))
  tot en met maandag 21 december 2026, 10:07 (doorgestuurde samenvatting van de stand-up door Mahir).
- **Gevraagd door:** Losseny, 21 december 2026: *"haal mijn mails op"*.
- **Gemaakt door:** Claude, 21 december 2026, met Gmail (inbox en verstuurd) en het portaal (`mijn_werk`, `werk_lezen`). De pdf met de overdracht van
  Dennie is geopend; de andere bijlagen niet.
- **Niet gedaan:** niets verstuurd, geen concept in Gmail, niets gewijzigd in het portaal.
- **Overgeslagen:** reclame van Apple en iCloud, een nieuwsbrief van Linear, en een mail van Claude dat de uitgaande IP-adressen van Anthropic vanaf
  19 januari 2027 kunnen wijzigen (alleen van belang bij een IP-allowlist).

**Achtergrond:** Dennie is vrij van maandag 21 december 2026 tot en met maandag 4 januari 2027 en is er dinsdag 5 januari weer. Op vrijdag 18 en
zaterdag 19 december stuurde hij een overdracht met per persoon wat er moet gebeuren, en apart een mail per klant of onderwerp. Hij vraagt per punt
"inchecken, opvolgen en oppakken": in de stand-up van maandag 21 december, 09:30, zeggen wie wat pakt en het daarna op eigen naam zetten in het portaal.
Geld, facturen, offertes akkoorden, bestellingen van licenties en Care Plus, contracten en HR blijven bij Dennie.

De uitkomsten zijn een **voorstel van Claude**, tenzij er "besluit" staat.

## 1. Gevraagd aan Losseny

| Mail | Wat er gevraagd wordt | Termijn | Uitkomst |
|---|---|---|---|
| [Overdracht](../../intern/overleg/mail/2026-12-19-overdracht-21-december-tot-4-januari-dennie.md) (Dennie, 19 december, aan iedereen) | punt 5: de back-ups van Neryx repareren, de volle schijf nakijken, en in Fleet kijken of Neryx draait bij IJzer & Schroot Putten, KNHS Ermelo en de Sea Huntress | deze week, vóór de kerst | **taak**. De back-up is klaar (PRO-1456, 20 december 2026); de schijf (PRO-1405) en Fleet nog open |
| idem | punt 12: MY Treehouse nakijken en uitzoeken welke IT-partij hun IT kan oppakken; "Losseny of Mahir" | vóór 5 januari 2027 | **taak**, afspreken met Mahir |
| idem | punt 13: foto van de managementserver van Booking.com naar Dennie; "wie er het eerst is" | vóór 5 januari 2027 | **taak** als jij als eerste op kantoor bent |
| idem | punt 15: RH Marine, drie opties voor redundantie zonder dubbele opslag en een korte scope voor de GigE Vision-encoder; nog niet naar de klant; "Losseny en Mahir" | vóór 5 januari 2027 | **taak**, met Mahir |
| idem | punt 16: jouw punten voor de strategiesessie (WBSO-uren vanaf 1 januari, vaste tijd voor Neryx, Mahir erbij) naar Dennie | vóór 6 januari 2027 | **taak** (was al nr 37) |
| idem, pdf, dia "Losseny" | dienst in week 53 (28 december tot en met 3 januari), vervanger Edwin; ook: Care-onboarding KNHS en Putten (SER-919 en SER-920), toegang van Amine in Neryx (VPN, waar zijn account nog bij kan, de verlopen API-key van de agent), TeamViewer 15.84.7 op de eigen DZT-apparaten (bij Treehouse eerst toegang vragen), Chanel met Jona, het portaal in C# opzetten | week 52 en 53 | **taken**; zie §4 voor de verschillen met het portaal |
| [Supportmail naar het portaal](../../development/dzt-portal/mail/2026-12-19-supportmail-naar-portaal-linear-opzeggen-dennie.md) (Dennie, 19 december, aan Losseny en Jona) | stap 1: in Google Workspace de gebruiker `support-inbox@` maken (sterk wachtwoord, 2FA, gegevens in 1Password), lid van de groep support@, doorsturen naar Linear laten staan. Stap 2: de mailbox in het portaal koppelen (Mail, Instellingen, Supportmailbox aanwijzen). Later stap 4 en 5 | "zo snel mogelijk stap 1, zodat de proefweek kan beginnen" | **taak, dringend**. Hoort bij PRO-1506. Let op: "gegevens in 1Password" terwijl de keuze voor de kluis nog open is |
| [Chanel: licentie en Care Plus](../../klanten/circet/mail/2026-12-18-chanel-licentie-en-care-plus-dennie.md) (Dennie, 18 december, aan Jona en Losseny) | zodra Chanel bevestigt: bij Sam (Milestone) nagaan dat het SLC bij DZT staat, bij BusinessCom een quote voor alleen Care Plus op 42 licenties vragen en meteen bestellen, met inkoopordernummer IO260671; zelf navragen bij Barry en Sam als het stil blijft; Barry data in januari geven voor het onderhoud van Chanel | **vóór 31 december 2026** (daarna alleen nog drie jaar) | **taak**, samen met Jona. Dennie gaf zijn akkoord voor deze bestelling |
| [Onderhoud Louis Vuitton](../../klanten/circet/mail/2026-12-19-onderhoud-lv-datum-voor-barry-dennie.md) (Dennie, 19 december, aan iedereen) | een dag in januari kiezen en Barry een voorstel met datum en tijd sturen, als het kan samen met Chanel PC Hooftstraat; daarna in de agenda en in het portaal | Barry vroeg het op 14 december | **taak** (was nr 30); nog niet verdeeld |
| [NHG, nieuwe opnameserver](../../klanten/nhg/mail/2026-12-19-archiver-nhg-dennie.md) (Dennie, 19 december, aan Jona, Losseny en Edwin) | voorstel: Losseny de serverkeuze en de opslag, en nagaan of 2 x 12 TB in RAID 1 genoeg marge geeft bij de echte bitrate; Edwin de offerte en het contact; Jona de uren en de camera's. Maandag laten weten of de verdeling werkt | Cindy deze week laten weten wanneer de offerte komt; besluit in januari | **taak** voor de serverkeuze en de opslag; nieuwe klant (nog niet in het portaal) |
| [Boka Spearfish (Boskalis)](../../klanten/boskalis/mail/2026-12-19-boka-spearfish-offerte-of-202633-dennie.md) (Dennie, 19 december, aan Edwin, Losseny en Jona) | op 22 december bij Wouter navragen als er nog geen bericht is (Edwin stond in cc); afspreken wie op 4 januari aan boord gaat; een order direct naar Dennie | 22 december 2026 en 4 januari 2027 | **taak**: afspreken wie aan boord gaat. Het navragen ligt voor de hand bij Edwin |
| [Alles on-prem, alleen via VPN met 2FA](../../intern/beveiliging/mail/2026-12-19-alles-on-prem-via-vpn-met-2fa-dennie.md) (Dennie, 19 december, aan Losseny en Jona) | meedenken over vijf vragen (hardware, VPN met 2FA, wat van buiten bereikbaar moet blijven, back-up en herstel, wat van de cloud af kan), met een voorstel en de kosten; nog niet bouwen | bespreken op 5 januari 2027 | **taak**, met Jona. Hangt samen met PRO-1503 en PRO-1504 |
| [RustDesk uitproberen](../../intern/teamviewer/mail/2026-12-19-rustdesk-uitproberen-dennie.md) (Dennie, 19 december, aan Losseny en Jona) | de client installeren; een kort kennisartikel met het adres en de publieke sleutel ("Losseny heeft het adres en de publieke sleutel"); onderling testen, dan bij één klant met akkoord; opschrijven wat werkt | TeamViewer verlengt in april | **taak** (hoort bij SER-907), met Jona |
| [Mobile Client via VPN of proxy](../../intern/beveiliging/mail/2026-12-19-mobile-client-via-vpn-of-proxy-dennie.md) (Dennie, 19 december, aan Losseny, Mahir en Jona) | Losseny: de technische keuze uitwerken (VPN of proxy met MFA), ook of het samen met Neryx kan. Met Mahir Roy Elfering (Previder) bellen over de VPN bij Henz. Nog niet met Hans bespreken | geen | **taak**, met Mahir |
| [Notion en abonnementen opzeggen](../../intern/tools/mail/2026-12-19-notion-en-abonnementen-opzeggen-dennie.md) (Dennie, 19 december, aan Losseny en Jona) | gebruik je Notion nog, mis je iets in het portaal; Losseny: in de code van DZT Uren nakijken of er nog iets aan een Notion-sleutel vastzit; gebruik je Linear, Trello, Lucidchart of Cursor nog | **vóór 5 januari 2027** | **reageren**, na het nakijken van de code |
| [Samenvatting stand-up 18 december](../../intern/overleg/mail/2026-12-18-samenvatting-stand-up-jona.md) (Jona, doorgestuurd door Mahir op 21 december) | Losseny: back-ups en schijf; nagaan of Amine nog beheerder is van de VPN en met zijn account kijken waar hij nog bij kon, de verlopen API-key van de agent op de lijst; de eigen opzet met Markdown en Obsidian en de skills voor mail en uren delen. Portaal in C#: Losseny zet de structuur en de template op | geen | **taken**: opzet delen en de opzet van het portaal in C# zijn nieuw |

## 2. Ter informatie, geen actie

- **WBSO ingediend** ([mail](../../wbso/mail/2026-12-18-aanvraag-ingediend-thomas.md), Thomas, 18 december 2026, 10:15): alle wijzigingen verwerkt, het uurtarief wordt
  vanzelf EUR 33, de aanvraag is bij RVO ingediend, kopie als bijlage. Een adviseur van RVO belt waarschijnlijk voor een intake; inhoudelijke vragen
  doorverwijzen naar SubVice. Thomas noemt de twee administraties: uren per medewerker per dag, en een projectadministratie. Daarmee is nr 33 klaar.
- **4G-router** ([vervolg in de mail](../../intern/mail/2026-12-17-4g-toegang-bij-servermigraties-dennie.md), Dennie, 19 december): bij klanten staat
  de toegang via Neryx nog niet aan; idee: de Neryx-box een 5G-module geven; bij storing mag DZT er automatisch bij tot het is opgelost; MFA op
  router, Neryx en server. Bij Evos komt eerst Neryx; eigen permanente toegang via 4G accepteert Evos niet.
- **Ritme van updates** ([vervolg](../../intern/beveiliging/mail/2026-12-15-dotnet-framework-cve-2026-142748-dennie.md), 18 december): Mahir wil update
  master zijn en stelt woensdagochtend voor; Dennie wil gewone updates één keer per maand op dinsdag, met een week ervoor lokaal testen, en snelle
  updates zo snel mogelijk in overleg. Dennie noemt een overdrachtsfunctie in het portaal als idee voor later.
- **Coding conventions** ([vervolg](../../development/coding-conventions/mail/2026-12-14-coding-conventions-open-keuzes-jona.md)): Dennie, 17 december, 21:46: *"Geen mening haha Whatever works for you guys"*.
- **HVC, schijven** ([mail](../../klanten/hvc/mail/2026-12-18-schijven-cctv-servers-bevindingen-mahir.md), Mahir aan Arne, 18 december): op MSSVR1
  werkt de schijf in slot 9 niet sinds 2 juli; Mahir stelt drie stappen voor. In de overdracht is dit van Mahir.
- **Care-mails A en B** ([mail](../../intern/mail/2026-12-18-care-templates-a-en-b-dennie.md), 18 december): twee sjablonen over de updates van december.
  Volgens de overdracht niet versturen; op 8 januari 2027 wordt besloten hoe dat loopt.
- **Udemy** ([mail](../../intern/opleiding/mail/2026-12-18-udemy-inloggen-met-support-dennie.md)): inloggen met support@, cursussen in de development-uren.
- **Radboud Universiteit** ([mail](../../intern/mail/2026-12-18-radboud-universiteit-navraag-dennie.md)): Dennie vroeg naar versie 2.1; Jona en Losseny
  helpen bij technische vragen tijdens zijn vakantie. Volgens de overdracht plant Edwin de uitvoering bij akkoord.
- **XCIT-examen** ([mail](../../klanten/port-of-rotterdam/mail/2026-12-18-xcit-examen-milestone.md), Milestone, 18 december): het examen staat klaar
  in het account van Jacco van Geemert (Port of Rotterdam). Het gaat niet over jouw eigen TC1-examen; daarvoor wacht je nog op Dennie
  ([jouw mail van 18 december](../../intern/mail/2026-12-18-esim-en-tc1-examen-dennie.md)).
- **GitHub-tokens** ([mail](../../intern/beveiliging/mail/2026-12-17-github-tokens-dzt-portaal.md)): "dzt portaal" (17:34) en "dzt port" (22:31) op
  17 december; volgens Losseny op 18 december allebei door hemzelf gemaakt (nr 28).
- **Pand in Roelofarendsveen** ([mail](../../intern/mail/2026-12-19-pand-optie-roelofarendsveen-dennie.md)): Dennie deelt een locatie; geen vraag.

## 3. Tegenstrijdig of onduidelijk

- **SER-864 (Henz):** stond in jouw prioriteitenlijst als nr 7, maar Dennie zette het ticket op 18 december 2026 op naam van Mahir [gecontroleerd
  21 december 2026 in het portaal]. In de overdracht is "Henz: alle tickets" ook van Mahir.
- **SER-919 (Putten):** de dia van Losseny noemt "Care-onboarding KNHS en Putten (SER-919 en 920)", maar SER-919 staat in het portaal sinds 17 december
  op naam van Mahir; SER-920 staat op jouw naam.
- **Treehouse:** in de mail "Losseny of Mahir" (nakijken en IT-partij); op de dia van Losseny alleen TeamViewer bij Treehouse.
- **Supportmail:** de inloggegevens van `support-inbox@` moeten volgens Dennie in 1Password, maar de keuze voor de kluis staat nog open (PRO-1514 wacht
  daar ook op).
- **Stand-up van 21 december, 09:30:** daar zou iedereen inchecken. Niet bekend wat daar is afgesproken.

## 4. Portaal

[gecontroleerd 21 december 2026, `mijn_werk`]: PRO-1456 (back-up) is op 20 december klaar gezet; PRO-1514 (token en sleutel in de kluis) is nieuw en
wacht op de kluis; SER-864 staat op naam van Mahir. De nieuwe vragen uit de mail (supportmailbox, Fleet, Treehouse, RH Marine, on-prem, RustDesk, Mobile
Client, Notion, NHG, Boka Spearfish) staan nog niet als taak op jouw naam.

## Logboek

- **21 december 2026** (Losseny vroeg; Claude schreef): eerste versie.
- **24 december 2026** (Losseny: *"thomas had ook een reactie gestuurd heb je die ook en moeten we daar nog wat mee??"*): de mail van Thomas van 18 december stond hier alleen als "ter informatie", maar er hoort werk bij: de ingediende aanvraag (bijlage) nakijken en bewaren (nr 85), de administratie voor 1 januari (nr 36), en het aanbod van Thomas om in januari te helpen.
