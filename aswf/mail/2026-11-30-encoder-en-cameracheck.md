# ASWF — Re: ASWF encoder- en cameracheck: 5 dagen in jullie agenda, rapport vrijdag 18 december (30 november 2026)

- **Wat het is:** een mailwisseling van vier berichten. Dennie geeft Jona en Mahir de opdracht om in vijf ingeplande dagen uit te zoeken of de beelden van de ASWF-encoder (Pleora iPORT Analog-Pro, in bruikleen van RH Marine) in Milestone te krijgen zijn, met een rapport als resultaat. Jona en Mahir melden op welke dagen zij niet kunnen.
- **Van / aan / cc:**
  1. Dennie Zaad aan Jona Van der Kroon en Mahir Ezmar; cc Losseny Diaby en Edwin Nieuwenhuyse.
  2. Jona Van der Kroon aan Dennie Zaad, Mahir Ezmar en Losseny Diaby; geen cc.
  3. Dennie Zaad aan Jona Van der Kroon; cc Mahir Ezmar en Losseny Diaby.
  4. Mahir Ezmar aan Dennie Zaad; cc Jona Van der Kroon en Losseny Diaby.
- **Datum en tijd (Nederlandse tijd; Gmail geeft UTC, UTC+1):** alle op maandag 30 november 2026: (1) 08:20, (2) 08:37, (3) 08:38, (4) 09:32.
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Re: ASWF encoder- en cameracheck: 5 dagen in jullie agenda, rapport vrijdag 18 december", thread-id `1a22b53952b82eed`.
- **Bijlagen:** bij bericht 1: `ASWF Pleora-onderzoek - briefing.pdf` (de inhoud is niet opgehaald). Overige berichten: geen.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026.
- **Let op:** spelregel 3 in bericht 1 zegt dat de inhoud van de stick en de projectinformatie intern blijven en niet naar AI-diensten geüpload worden. Dit bestand bevat alleen de mailtekst; de bijlage is niet geopend.

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; de woorden zijn niet gewijzigd. De Google-omleidingslink naar het portaal is teruggebracht tot het doeladres.

### Bericht 1 — Dennie Zaad, 30 november 2026, 08:20

> Hoi Jona en Mahir,
>
> Ik wil vóór de kerstvakantie een onderbouwd antwoord op de vraag of we de beelden van de ASWF-encoder (met de coax-camera erop) in Milestone krijgen, en zo niet, hoe het dan wel kan. Daarom heb ik er nu echt dagen voor vastgezet in jullie agenda. Op die dagen werken jullie alleen hieraan. Ga er echt de diepte in.
>
> *Ingepland (09:00 tot 17:00, kantoor Alphen)*
>
> 1. Woensdag 2 december: Jona en Mahir
> 2. Donderdag 3 december: Jona
> 3. Vrijdag 4 december: Jona en Mahir (Mahir, laat even weten of vrijdag lukt)
> 4. Maandag 7 december: Jona en Mahir
> 5. Donderdag 10 december: Jona (rapport afronden)
>
> Kan een dag echt niet, schuif hem dan zelf naar een andere dag vóór 10 december en laat het me weten. Schrappen is geen optie.
>
> *Wanneer ik wat wil zien*
>
> 1. Donderdag 3 december, eind van de dag: korte tussenstand. Beeld in eBUS ja/nee, beeld in Milestone ja/nee.
> 2. Vrijdag 18 december, uiterlijk 12:00: het rapport bij mij. Daarna bespreken we het samen.
>
> *Portal*
>
> 1. Project ASWF: https://portal.dztechnologies.dev/werk#project/6
> 2. Hoofdtaak: PRO-1299 "Test met de streams uitvoeren (Encoder met Coax camera toevoegen aan Milestone)", deadline 11 december, prioriteit hoog.
> 3. Jona, PRO-73 "Dual stream haalbaarheid" staat ook op jouw naam. Neem je conclusie daarover mee in hetzelfde rapport.
> 4. Schrijf jullie uren op het project ASWF.
>
> *Wat we al weten van de encoder*
>
> 1. Apparaat: Pleora iPORT Analog-Pro, in bruikleen van RH Marine. Zet twee analoge composietkanalen (PAL/NTSC) om naar GigE Vision, tot 30 fps per kanaal.
> 2. GigE Vision en GenICam zijn machine-vision-standaarden, geen CCTV-standaarden. Het beeld is naar verwachting ongecomprimeerd: geen H.264 en geen RTSP. Er is geen Milestone-driver voor GigE Vision gevonden.
> 3. Software: Pleora eBUS (SDK en eBUS Player), op de USB-stick die bij de encoder ligt.
> 4. Licentie: volgens Amine vraagt de Pleora-SDK een licentie per apparaat als de encoder niet van Pleora is. Deze is wel van Pleora, dus check of de SDK dan zonder extra licentie draait, en wat het anders kost.
> 5. Aan boord wordt de encoder waarschijnlijk via multicast uitgelezen. Test of een tweede pc kan meeluisteren zonder de encoder zelf aan te sturen.
> 6. Achtergrond van de MPEG-TS-kant (Amine, 28 oktober): de Universal Driver neemt geen metadata mee, H.265 moet naar H.264, en Milestone vangt uitval van één van de twee redundante streams niet zelf op. Niet de kern van deze klus, maar houd het mee in je advies.
>
> *Aanpak (zelfde volgorde als de briefing van 28 oktober, die zit als bijlage bij deze mail)*
>
> 1. Inventariseren: inhoud van de stick, type, serienummer en firmware van de encoder. Werk op een lab-pc in een apart netwerksegment.
> 2. Beeld in eBUS Player met de coax-camera: resolutie, fps, pixelformaat, bandbreedte per kanaal, multicast.
> 3. Route A, rechtstreeks in Milestone: Add Hardware automatisch en handmatig, ONVIF, Universal Driver, en een eventuele plugin op de stick. Leg het ook vast als het niet lukt.
> 4. Route B, een eigen brug: GigE Vision ophalen (eBUS SDK, of GStreamer met Aravis), omzetten naar H.264, aanbieden als RTSP (bijvoorbeeld MediaMTX) en toevoegen via de Universal Driver. Meet per stream: CPU, vertraging glas tot glas, stabiliteit over een paar uur, en herstel als de encoder even wegvalt.
> 5. Route C, een eigen Milestone-driver: alleen haalbaarheid via de MIP SDK (Driver Framework), met een urenschatting. Bouwen hoeft niet.
>
> *Het rapport (Word of PDF)*
>
> 1. De opstelling: hardware, versies, netwerk en een schema.
> 2. Per route: wat jullie deden, wat werkte en wat niet, en waarom, met screenshots.
> 3. Metingen per stream: CPU, vertraging, bandbreedte en stabiliteit.
> 4. Licenties: eBUS en Milestone (per stream of per apparaat).
> 5. Advies: welke route voor aan boord, wat er nog nodig is, de risico's, en een urenschatting om het productierijp te maken, met de rekensom erbij.
>
> "Kan niet" is ook een antwoord, maar dan wel met een oplossing erbij.
>
> *Spelregels*
>
> 1. Bruikleen: geen firmware-updates of instellingen die niet terug te zetten zijn zonder overleg met mij. Alles gaat compleet terug naar RH Marine.
> 2. Alles bij elkaar: één doos en één map onder de naam "ASWF Pleora-onderzoek". Is er in oktober al iets gedaan, bouw daarop voort.
> 3. Vertrouwelijk: de inhoud van de stick en de projectinformatie blijven intern. Niets uploaden naar openbare tools, forums of AI-diensten.
>
> Losseny, jij staat in de cc zodat je weet wat er speelt.
>
> Vragen? Bel of app me gerust.
>
> With kind regards,
>
> [handtekening weggelaten]

### Bericht 2 — Jona Van der Kroon, 30 november 2026, 08:37

> Hi Dennie, duidelijk!
>
> Woensdagen kan ik niet dat zijn mijn nieuwe schooldagen. Woensdag 2 december zou dan voor mij vervallen.
>
> Ik zie momenteel geen andere dag die zou schikken. Mahir kan eventueel er zelf aan werken de 2e?
>
> *with kind regards,*
>
> [handtekening weggelaten]
>
> [geciteerd eerder bericht weggelaten]

### Bericht 3 — Dennie Zaad, 30 november 2026, 08:38

> Hey,
>
> Ah ja concepten.
> Plan t zelf in, maar doe dat wel and stick with it.
> We worden ervoor betaald dus is gewoon project werk.
>
> With kind regards,
>
> [handtekening weggelaten]
>
> [geciteerd eerder bericht weggelaten]

### Bericht 4 — Mahir Ezmar, 30 november 2026, 09:32

> Hoi Dennie,
>
> Ik kan helaas niet op woensdag 2 december en vrijdag 4 december.
>
> [geciteerd eerder bericht weggelaten]
>
> --
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- **Taak aan anderen (Jona en Mahir); Losseny staat ter informatie in de cc.** Letterlijk: "Losseny, jij staat in de cc zodat je weet wat er speelt." In bericht 2 staat Losseny in Aan, maar Jona antwoordt daar aan Dennie; van Losseny wordt niets gevraagd.
- Wat Dennie van Jona en Mahir vraagt: op de ingeplande dagen (2, 3, 4, 7 en 10 december 2026, 09:00 tot 17:00, kantoor Alphen) uitzoeken of de beelden van de ASWF-encoder in Milestone te krijgen zijn, via de routes A, B en C, en daarover een rapport schrijven.
- **Deadlines (letterlijk):**
  - "Donderdag 3 december, eind van de dag: korte tussenstand. Beeld in eBUS ja/nee, beeld in Milestone ja/nee."
  - "Vrijdag 18 december, uiterlijk 12:00: het rapport bij mij."
  - Hoofdtaak PRO-1299: "deadline 11 december, prioriteit hoog".
- **Stand na de vier berichten:** Jona kan niet op woensdag 2 december (schooldag) en ziet geen vervangende dag; Mahir kan niet op woensdag 2 en vrijdag 4 december. Dennie: "Plan t zelf in, maar doe dat wel and stick with it." Een nieuwe planning staat niet in de thread.
- **Nummers:** PRO-1299 (hoofdtaak), PRO-73 ("Dual stream haalbaarheid", op naam van Jona); project ASWF (project 6 in het portaal). **Namen:** Jona en Mahir (uitvoerders), Dennie (opdrachtgever), Edwin en Losseny (cc), Amine (eerdere briefing van 28 oktober), RH Marine (eigenaar van de encoder).
