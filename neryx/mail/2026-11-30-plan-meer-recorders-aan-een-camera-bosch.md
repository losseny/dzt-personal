# Plan: zien of er meer recorders aan een camera hangen (Bosch, inkoppelbaar in Neryx) (30 november 2026)

- **Wat het is:** mail van Dennie Zaad aan Mahir, Jona en Losseny met een plan in vier fasen om te detecteren of een camera door meer dan één recorder wordt uitgelezen, eerst voor Bosch en later in te koppelen in Neryx.
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Mahir Ezmar (mahir@dztechnologies.nl), Jona van der Kroon (jona@dztechnologies.nl) en Losseny Diaby (losseny@dztechnologies.nl); geen cc.
- **Datum en tijd:** maandag 30 november 2026, 14:43 Nederlandse tijd (API: 2026-11-30T13:43:17Z). Dat is de dag vóór de indiensttreding van Losseny op 1 december 2026.
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Plan: zien of er meer recorders aan een camera hangen (Bosch, inkoppelbaar in Neryx)", thread-id 1a22cb246ca9e435.
- **Bijlagen en links:** geen bijlagen. Links (de inhoud is niet opgehaald):
  - Keenfinity, RTSP usage with Bosch VIP devices: https://knowledge.keenfinity-group.com/video-systems/article/how-is-rtsp-usage-supported-with-bosch-vip-devices
  - Bosch community, RTSP multicast via SDP file: https://community.boschsecurity.com/t5/Security-Video/How-to-setup-RTSP-Multicast-by-use-of-SDP-file/m-p/47923
  - Milestone forum, same hardware, different IP addresses: https://forum.milestonesys.com/t/add-same-hardware-using-different-ip-addresses/11707
  - Milestone forum, same device on different recording servers: https://forum.milestonesys.com/t/filter-out-events-from-same-device-on-different-recording-servers/10353
  - Genoemd: de repo dzt-neryx op GitHub (README, CLAUDE.md, de Guardian-map), guardian-config.json, de debugpagina http://<camera-ip>/rtsp.htm.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026

## De mail (letterlijk)

De Google-redirect-URL's zijn ingekort tot de doel-URL.

> Hoi,
>
> Hieronder het plan om te kunnen zien of een camera door meer dan één
> recorder wordt uitgelezen, bijvoorbeeld door twee losse XProtect-systemen.
> Eerst voor Bosch, zo opgezet dat het later in Neryx Monitoring past.
>
> *Kort*
>
>    - Milestone ziet dit zelf niet. XProtect weet niet dat een camera ook in
>    een ander systeem hangt.
>    - De camera weet het wel. Bosch toont de actieve RTSP-sessies op een
>    debugpagina: http://<camera-ip>/rtsp.htm.
>    - Het netwerk laat het altijd zien: elke recorder trekt een eigen stream
>    vanaf een eigen IP.
>    - Dit is nog niet getest op een echte camera. Alles hieronder komt uit
>    documentatie van Bosch/Keenfinity en het Milestone-forum.
>
> *Fase 1: proef op één camera (een kwartier)*
>
>    1. Neem een Bosch-camera waar precies één recording server aan hangt en
>    open rtsp.htm. Staat die server er met IP? Dan werkt de methode op deze
>    firmware.
>    2. Voeg dezelfde camera toe aan een tweede testsysteem. Verschijnt er
>    een tweede sessie?
>    3. Noteer firmwareversie en platform (CPP-generatie). De pagina kan per
>    firmware verschillen.
>
> Twee dingen die deze proef beantwoordt: of het client-IP altijd in de lijst
> staat, en of de Bosch-driver van Milestone video via RTSP ophaalt. Loopt de
> video via RCP+, dan blijft de pagina leeg terwijl er wel wordt opgenomen.
>
> *Fase 2: als fase 1 niet werkt*
>
>    - Capture of mirror-poort op de camerapoort, filter op het camera-IP.
>    Elk bron-IP met een lopende videostream is een recorder. Werkt voor elk
>    merk.
>    - Syslog op de camera's aanzetten, zodat achteraf zichtbaar is welke
>    IP's inlogden.
>    - Als we bij beide systemen kunnen: per management server de
>    hardwarelijst met IP en MAC exporteren (MilestonePSTools) en dubbele MAC's
>    zoeken. Vindt alleen systemen die we kennen.
>
> *Fase 3: los script*
>
> Eén PowerShell 5.1-script dat de lijst camera's uit XProtect haalt, per
> Bosch-camera de sessies uitleest en elk client-IP vergelijkt met de eigen
> recording servers van die site. Een IP dat daar niet bij hoort is een
> bevinding. Alleen lezen, het script verandert niets op de camera of in
> Milestone.
>
> *Fase 4: inkoppelen in Neryx*
>
> Ik heb de repo dzt-neryx op GitHub bekeken (README, CLAUDE.md en de
> Guardian-map). Daar past het zo in:
>
>    - Guardian schrijft bevindingen naar C:\ProgramData\DZT\Guardian
>    (status.json en findings-jsonl, schema dzt.guardian.finding/2). De Agent
>    leest die uitvoer en meldt aan de Bridge.
>    - Het script uit fase 3 schrijft dus in datzelfde schema, met een eigen
>    runbookcode. Voorstel: CAM-CONN-01, "camera wordt door een onbekende
>    recorder uitgelezen", ernst WARN. De naam is een voorstel, de exacte velden
>    nemen we over uit de watchdog.
>    - Daarmee hoeft er aan Agent, Bridge en Fleet niets te veranderen: de
>    bevinding komt vanzelf op het dashboard.
>    - Het is een leesactie en valt dus buiten FM_ACTION_GATE_V1.
>    - Naar DZT gaan alleen camera-id, aantal sessies en de onbekende IP's.
>    Geen beeld, conform de vaste regels in de repo.
>    - De lijst met eigen recorders hoort in guardian-config.json, niet in
>    het script.
>
> *Open punten*
>
>    - Heeft het account waaronder Guardian draait leesrechten op de
>    camera's? Het script heeft per camera een login nodig.
>    - Hoe vaak meten? Eén keer per dag lijkt genoeg; een tweede recorder is
>    geen storing maar een afwijking.
>    - Failover recording servers en bewuste dubbele opname moeten op de
>    lijst met bekende recorders, anders geeft elke failover een melding.
>    - Andere merken (Axis, Hanwha) hebben geen rtsp.htm. Daarvoor blijft
>    fase 2 de route, of een eigen uitleesmethode per merk.
>
> Mijn voorstel: fase 1 deze week op één camera in het lab. Pas als dat werkt
> bouwen we het script.
>
> Bronnen:
> Keenfinity: RTSP usage with Bosch VIP devices
> <https://knowledge.keenfinity-group.com/video-systems/article/how-is-rtsp-usage-supported-with-bosch-vip-devices>
> Bosch community: RTSP multicast via SDP file
> <https://community.boschsecurity.com/t5/Security-Video/How-to-setup-RTSP-Multicast-by-use-of-SDP-file/m-p/47923>
> Milestone forum: same hardware, different IP addresses
> <https://forum.milestonesys.com/t/add-same-hardware-using-different-ip-addresses/11707>
> Milestone forum: same device on different recording servers
> <https://forum.milestonesys.com/t/filter-out-events-from-same-device-on-different-recording-servers/10353>
> We willen dit zo goed mogelijk maken dat het de integreren valt bij neryx,
> maar zou wel cool zijn.
>
> Zorg dat dit bij iemand op de plank komt, geen haast.
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- Losseny is een van de drie geadresseerden (Aan), naast Mahir en Jona. De mail spreekt niemand bij naam aan ("Hoi,").
- Dennie vraagt de groep om ervoor te zorgen dat iemand dit oppakt, zonder haast: "Zorg dat dit bij iemand op de plank komt, geen haast." Wie het oppakt, staat niet in de mail. Het is dus geen taak die uitdrukkelijk aan Losseny is toegewezen.
- Voorstel van Dennie voor de eerste stap: "Mijn voorstel: fase 1 deze week op één camera in het lab. Pas als dat werkt bouwen we het script." ("deze week" is de week van 30 november 2026.) Een harde deadline staat er niet.
- Genoemde codes: runbookcode CAM-CONN-01 (een voorstel voor de naam), schema dzt.guardian.finding/2, FM_ACTION_GATE_V1. Geen ticket- of issuenummers.
- Let op: de mail beschrijft de repo dzt-neryx met Agent, Bridge en Fleet. Welke repo dat precies is ten opzichte van de Python-neryx, staat niet in de mail.
