# Concept, versie 2: reactie aan Dennie op de Neryx-roadmap (technische check vóór SubVice)

> **Opgesplitst op 5 december 2026** (op verzoek van Losseny). Dit lange concept is vervangen door drie mails en een
> bijlage in dezelfde map: `mail-1-eerst-dit-fouten-en-backup.md`, `mail-2-wbso-drie-beslissingen.md`,
> `mail-3-antwoorden-op-je-vragen.md` en `bijlage-vraagstukken.md`. Dit bestand blijft staan als bron; gebruik het niet
> meer om te versturen.

- **Wat het is:** een conceptantwoord op de mail van Dennie van 4 december 2026, 14:17 ("Neryx-roadmap definitief:
  technische check vóór SubVice"). **Niet verstuurd.** Geschreven door Claude in de naam van Losseny.
- **Waarom een versie 2:** de eerste versie (`concept-reactie-dennie-roadmap.md`, 4 december 2026) is van vóór de
  beoordeling van de knelpunten. Op 5 december 2026 heeft Losseny alle 28 knelpunten beoordeeld en aangescherpt; deze
  versie neemt die eindstand over. De eerste versie is niet gewijzigd en blijft staan.
- **Bijgewerkt later op 5 december 2026** (op verzoek van Losseny: *"werk de conceptreactie aan dennie bij met k29 en de
  drie ideeën"*): het herstel-vraagstuk (T2) heeft nu ook een deel "vooraf" (K-29, onderdeel van K-5), met vier
  bevindingen uit de code (deel 1 punt 9, deel 2, vraag 1, 2 en 3); en drie ideeën waar Dennie over mag oordelen (deel 2
  en deel 6). De drie ideeën komen uit redeneren en zijn **niet nagegaan** in de code of bij Milestone.
- **Nogmaals bijgewerkt op 5 december 2026** (op verzoek van Losseny: *"werk de conceptreactie aan dennie bij met de
  functiekaart"*): een nieuw deel 2b met wat de functiekaart opleverde (wat sterker werd, wat ik als bruikbare basis zie,
  en zes fouten en risico's die los van de WBSO aandacht vragen); scherpere antwoorden bij vraag 1 en 3; twee punten in
  deel 6. De functiekaart staat in `~/Projects/roadmap/internal/neryx-functiekaart.md`. Drie van de vier lezers konden
  alleen bestanden openen en niet zoeken; wat in deel 2b als fout of risico staat, heeft Claude zelf nagelezen. **Niets is
  getest op een echt systeem, en wat in de productiedatabase staat, is niet gezien.**
- **Termijn van Dennie:** uiterlijk woensdag 9 december 2026; daarna gaat het naar Thomas (SubVice).
- **Waar het op steunt:**
  - de twee PDF's op Drive (gelezen op 4 december 2026) en de eerste versie van 2 december 2026 (gelezen op 5 december);
  - de controle in de code van neryx (commit `c4df0cb`) en neryx-client-guardian (`4e63410`):
    `~/Projects/roadmap/internal/overleg-dennie-subvice.md` §7.2, §7.5 en §8;
  - de beoordeling van 5 december 2026: `~/Projects/roadmap/wbso/beoordeling-knelpunten.md` ("Eindstand na de
    aanscherpingen") en per knelpunt `~/Projects/roadmap/wbso/knelpunten/`;
  - documentatie van Milestone, nagelezen op 5 december 2026 (bronnen B35, B36 en B37 in de roadmap). **Documentatie, niet
    getest.**
- **Wat er anders is dan in versie 1:** deel 1 punt 5 en 7 (T8 en T1, nu met wat Milestone zelf zegt), een nieuw punt 8
  (T4), deel 2 helemaal (de eindstand), vraag 8, 10 en 11 in deel 3, en deel 5 en 6. Van de elf **[INVULLEN]** zijn er drie
  vervallen; er staan er nu twaalf, waarvan vier nieuw.
- **Vóór het versturen zelf doen:**
  1. Alles tussen **[INVULLEN: …]** invullen.
  2. Nagaan of je achter elke uitspraak staat: het is jouw naam die eronder staat. De antwoorden op de vragen komen uit een
     controle van de code door Claude en een agent; de uitspraken over Milestone komen uit documentatie, niet uit een test.
  3. De omschrijvingen van de knelpunten zijn voorstellen van Claude; de oordelen (geldig, twijfelgeval) zijn van jou.
  4. De toon en de lengte aanpassen. Deze versie is lang; deel 2 kan ook als bijlage of in een gesprek.
  5. Beslissen of deel 5 (de WBSO-punten) in deze mail hoort of in een gesprek.

---

**Aan:** Dennie
**Onderwerp:** Re: Neryx-roadmap definitief: technische check vóór SubVice

Hoi Dennie,

Ik heb beide versies gelezen, je vragen in de code nagelopen (neryx `c4df0cb`) en daarna alle technische knelpunten die ik
kon vinden één voor één langs de WBSO-regels gelegd. Kort vooraf: de versie voor SubVice zit goed in elkaar, en de
uitgangssituatie klopt met de code. Wat ik zou aanpassen, wat ik mis, en de antwoorden op je vragen staan hieronder.
Onderaan staat wat ik van jou nodig heb.

De belangrijkste uitkomst: ik kom op **tien vraagstukken die ik kan verdedigen**, waarvan er vijf niet als eigen vraagstuk
in het document staan, en op **drie twijfelgevallen** waar ik jouw oordeel bij nodig heb (waaronder T4). Daarnaast heb ik
**drie ideeën** die niet uit de code komen maar uit de vraag wat Neryx in essentie hoort te doen; die leg ik aan je voor.
Tot slot heb ik een kaart laten maken van alles wat Neryx doet, functie voor functie. Die leverde geen nieuwe vraagstukken
op, wel betere onderbouwing, en een paar dingen die los van de WBSO niet kunnen wachten (deel 2b).

## 1. Klopt het technisch, en wat moet eruit? (versie voor SubVice)

1. **T3, "Geen enkel bestaand signaal geeft dit onderscheid".** De Smart Client-plugin van de Client Guardian meet al per
   tegel of de tijd van het beeld nog verandert, en sluit een geminimaliseerd venster en een offline camera uit. Dat is
   bestaande kennis en hoort bij de uitgangssituatie. Wat nieuw is: het vaststellen aan de serverkant, zonder dat er een
   werkplek naar de camera kijkt.
2. **Uitgangssituatie, "het schakelen van een PoE-poort [werkt] alleen voor één switchfamilie".** "Werkt" is te sterk. De
   code kent alleen de opdrachten van Cisco IOS, leest het antwoord van de switch niet (meldt dus altijd "gelukt"), en loopt
   in productie nooit, omdat de inloggegevens van de switch niet worden meegegeven. Ik zou schrijven "bestaat alleen voor
   één switchfamilie en is niet in het veld beproefd".
3. **T1, "een mislukte aanroep geeft een lege waarde in plaats van een fout".** Dat klopt maar half: de agent meldt dan wel
   dat het VMS onbereikbaar is. Een beter voorbeeld is sabotage: de agent vraagt bij elke peiling de gebeurtenissen van de
   laatste tien minuten op. De melding sluit daardoor vanzelf na ongeveer tien minuten, ook als de camera nog afgedekt is,
   en een fout in de opvraging wordt stil "geen sabotage".
4. **T2, testaanpak: "daarna per klantlocatie apart aanzetten".** Dat is uitrollen. Voor de WBSO eindigt het project als het
   werkingsprincipe is aangetoond; ik zou de test bij de testopstelling laten eindigen. Hetzelfde geldt voor het kiezen per
   klant welke storingen automatisch hersteld worden: dat bouwen we, maar het is gewoon werk.
5. **T1 moet zeggen wat Milestone zelf al doet.** Er staat dat de stroom na een herverbinding niet garandeert dat er niets
   ontbreekt. Volgens de documentatie van Milestone hervat de Events and State WebSocket API (vanaf XProtect 2023 R3, met
   de API Gateway) een sessie wél, als dat binnen 30 seconden gebeurt. Daarna komt er een nieuwe sessie, zonder melding van
   wat of hoeveel er gemist is; er zijn geen volgnummers; de toestand is alleen op te vragen voor meldingen die een
   toestand hebben (sabotage dus niet); en de oudere MIP-interface kan helemaal niet hervatten. Ik zou die 30 seconden als
   uitgangssituatie noemen. Het knelpunt wordt er smaller van, maar ook scherper: het gaat om alles wat langer duurt, en
   om bewijzen dat de toestand daarna klopt. "Met volgnummers" in de oplossingsrichting kan alleen over onze eigen nummers
   tussen agent en server gaan. De MIP SDK en de WebSocket zou ik beide als mogelijke weg noemen, zonder te kiezen.
6. **T8, "Wat er nieuw is".** Een lus die de bedoelde stand gelijktrekt en een journaal met een hashketen zijn bekende
   technieken. Het schakelen van een masker zelf is waarschijnlijk ook geen knelpunt: een medewerker van Milestone
   beschrijft op hun forum dat het via de REST API kan (PATCH op `privacyProtections`). Wat ik wel sterk vind: de
   documentatie van Milestone (2024 R1) waarschuwt dat het systeem overbelast kan raken als je privacymaskers vaak
   wijzigt, "for example once a week", zonder reden of grens. PGZ doet precies dat, mogelijk dagelijks. Dat zou ik voorop
   zetten: aantonen dat zones op tijdschema kunnen wisselen op een systeem dat daar niet voor gemaakt is, zonder
   overbelasting en zonder gat in de opname.
7. **T5, de QR-code.** Ondertekenen en compact coderen zijn bekend. Wat wel een echt probleem is voor schepen: na een
   verbindingsuitval stuurt de agent eerst de nieuwste meting en daarna de oude, en de server behandelt elke meting als
   "nu". Dat heb ik bij T1 ondergebracht (zie deel 2), want het is dezelfde vraag: klopt de toestand aantoonbaar.
8. **T4, de box.** "De standaard failover kent een onderbreking in de opname" klopt met de documentatie, maar Milestone
   biedt meer dan ik dacht: de Failover Recording Server is per camera in te stellen en voegt de opnames daarna zelf samen
   (alleen in Expert en Corporate), en voor het gat bij het overnemen verwijst Milestone naar opslag in de camera, die na
   een storing automatisch wordt opgehaald (vanaf Professional+). Opnames van een ander apparaat rechtstreeks in de
   database schrijven kan niet; de box zou zich moeten voordoen als een apparaat met eigen opslag (ONVIF Profile G of een
   eigen driver). Zie deel 2 en vraag 11.
9. **T2 mist het deel vóór de actie.** T2 vraagt "hoe begrens je de schade als de diagnose fout is (herstartbudget,
   volgorde, terugdraaien)". Een budget is een bekende techniek, en die ligt er al: maxima per dag, een afkoeltijd,
   risicoklassen en goedkeuring. Wat er niet ligt: v1 bepaalt nergens **wat een actie raakt**. Ons eigen ontwerp van
   september zegt het zelf: "Nothing tells a technician whether a runbook step is safe". In de code vond ik vier plekken
   waar een actie meer kan raken dan bedoeld (niet getest, het volgt uit de code):
   - van een switchpoort wordt alleen het laatste getal bewaard, dus `gi1/0/7` en `gi2/0/7` worden allebei poort 7;
   - er is geen controle of een poort een uplink is; een camera achter een tweede switch krijgt het nummer van de
     uplink, en die poort uit en aan haalt alle camera's daarachter weg;
   - `vms_camera_cycle` en de nameting kiezen het eerste kanaal van een apparaat, bij meerdere kanalen dus mogelijk
     een andere camera dan die met de storing;
   - een service herstarten kijkt niet wat er wordt opgenomen of of er failover is, en heeft geen afkoeltijd.
   Ik zou T2 daarom verbreden tot: aantonen dat een herstelactie veilig is en werkt, met vooraf vaststellen wat ze
   raakt, en achteraf aantonen dat zij de oorzaak was van het herstel. Het budget en de goedkeuring horen bij de
   uitgangssituatie.

## 2. Mis ik een vraagstuk, of kan iets concreter?

Ik heb 28 mogelijke knelpunten uit de code en de documentatie gehaald en ze elk langs vier vragen gelegd: wat lukt er
technisch niet, is het meer dan een bekende API aanroepen, is het meer dan een bekende techniek toepassen, en is het aan te
tonen met een proef die nog niet is gedaan. Dit is mijn inschatting, geen oordeel van RVO of van SubVice.

**Tien die ik kan verdedigen:**

| Vraagstuk | Waar het om gaat | In het document? |
|---|---|---|
| Toestand die aantoonbaar klopt | Eén toestand per camera uit gebeurtenissen en opgevraagde toestand, ook na een onderbreking die Milestone niet kan hervatten, bij metingen die te laat aankomen, en op de versies die klanten draaien | T1 |
| Bevroren beeld | Vaststellen dat het beeld bevroren is terwijl de camera online lijkt, aan de serverkant | T3 |
| Herstel: veilig en met bewijs | Vooraf vaststellen wat een herstelactie raakt en niet ingrijpen als dat niet vast te stellen is; achteraf aantonen dat de actie de oorzaak was van het herstel, niet alleen dat het weer werkt | T2, maar zonder het deel vooraf |
| Privacyzones op tijdschema | Zie punt 1.6 | T8 |
| Waar en waardoor | Aanwijzen in welke laag een storing zit en waardoor hij komt, uit tegenstrijdige signalen en uit logs zonder vaste opmaak | T7, maar pas in 2028 |
| Neemt de camera echt op | Afleiden wat een camera volgens de regels in Milestone moet opnemen, en aantonen dat hij dat doet | nee |
| Uitlezen binnen grenzen | Milestone van buitenaf volledig uitlezen met alleen de nodige rechten en een begrensde belasting van Management Server, database en recorder | nee |
| Service draait maar doet niets | Vaststellen dat een service die "Running" meldt ook werkelijk verwerkt | nee |
| Welk proces lekt geheugen | Op een server met alle rollen vaststellen welk proces de groei veroorzaakt, ook buiten de gewone tellers | nee |
| Websessie per gebruiker | Een lopende Web Client-sessie per gebruiker beëindigen (Privacy Guard) | nee |

Bij de vijf die niet in het document staan, het bewijs in het kort:

1. **Neemt de camera echt op.** Bij een klant waren 88 camera's online en "Recording" volgens alles wat Milestone biedt,
   terwijl 18 al 25 uur tot ruim 5 dagen niets hadden weggeschreven en 7 nog nooit iets hadden opgenomen. Dit is het
   sterkste veldvoorbeeld dat we hebben.
2. **Uitlezen binnen grenzen.** Het uitlezen gaf bij een klant 180 aanmeldingen per uur op de Management Server en 300.000
   regels in het auditlog in vijf dagen; een engineer van de klant vroeg of het kon stoppen. De oplossing van september is
   nooit nagemeten. Over SSH kwamen er nul camera's terug, en het camerarapport geeft wachtwoorden mee. Volledig, veilig
   en licht tegelijk lukt met geen van de bestaande wegen.
3. **Service draait maar doet niets.** Milestone geeft hier geen signaal voor. De vuistregels in het healthcheck-script
   (stilte in het log, poorten) gaven vals alarm of mogen 48 uur duren. Het herstel van T2 heeft dit nodig: "Running" na
   een herstart bewijst niets.
4. **Welk proces lekt geheugen.** Bij een klant zat ongeveer 10 GB in geheugen dat met de videokaart wordt gedeeld,
   onzichtbaar in de gewone tellers, en de watchdog die de Recording Server herstartte, veroorzaakte zelf de opnamegaten.
5. **Websessie per gebruiker.** De oplossing van juni is grof en voor één situatie gevonden.

**[INVULLEN: klopt dit met wat jij weet van de Server Guardian en Privacy Guard? De punten 3, 4 en 5 raken jouw toolkit.]**

**Drie twijfelgevallen, waar ik jouw oordeel bij vraag:**

1. **T4, twee camerastromen als één.** Ik kan dit nu niet verdedigen: ik heb het haalbaarheidsrapport niet gezien, ik weet
   niet of naadloos wisselen al een bekende techniek is, en het staat pas in 2028. Jona en Mahir kijken er nu naar; hun
   uren tellen niet. Wil jij beoordelen of dit meegaat?
2. **T4, de box neemt de opname over.** Zie punt 1.8: Milestone biedt het meeste al. Voor de WBSO vind ik het een
   twijfelgeval dat naar gewoon werk neigt. Dat we het bouwen, staat voor mij vast; ik neem het bij het ontwerp serieus
   mee. Welke edities van XProtect hebben de klanten waarvoor de box bedoeld is? Dat bepaalt welke weg er speelt.
3. **Pseudonimiseren vóór de AI-analyse.** Veel en lastig werk (vijf rondes lekken zoeken in oktober), maar in de kern
   patroonherkenning. Ik zou het aan Thomas voorleggen als open vraag, niet als vraagstuk.

**Drie ideeën om over na te denken: WBSO, of gewoon werk?** Deze komen niet uit de code. Ik heb gekeken naar wat Neryx
in essentie hoort te doen (zien, begrijpen, beslissen, ingrijpen, bewijzen) en waar we nog niets voor hebben. Ik heb ze
niet nagegaan in de code of in de documentatie van Milestone; het zijn vragen aan jou.

1. **Storing of bedoeld.** Een camera die uit staat, kan kapot zijn of bewust uitgezet: onderhoud, door de klant, het
   schip in de haven. Neryx weet nergens wat de bedoelde toestand is; een tabel voor onderhoudsvensters is in v1 alleen
   ontworpen, niet gebouwd. Zonder dit krijg je vals alarm, of herstel van iets wat iemand expres deed. Voor de WBSO
   schat ik het zwak in (een onderhoudsvenster is een functie), tenzij de bedoeling uit het systeem zelf moet worden
   afgeleid.
2. **Is het beeld bruikbaar.** T3 vangt een bevroren beeld. Een camera kan ook een lopend beeld geven dat niets waard
   is: verdraaid, onscherp, een vuile lens, 's nachts zwart. Voor de klant is dat dezelfde storing. Voor de WBSO schat
   ik het zwak in: beeldanalyse is een bekend vakgebied. Als product is het wel een gat.
3. **Is het bewijs compleet over de bewaartermijn.** "Neemt de camera echt op" vraagt of hij nu opneemt. De klant wil
   weten of het beeld van drie weken geleden er is als hij het nodig heeft: geen gaten achteraf, geen opnames die
   eerder verdwijnen dan ingesteld, geen archivering die stil mislukt. Dit kan volgens mij als uitbreiding onder "neemt
   de camera echt op".

**Wat ik als gewoon werk zie** (we doen het, maar het is geen S&O): T5 en T6 (opslaan en doorsturen, de QR-code, de box als
tijdbron, certificaten uitrollen), afspreken welke watchdog mag herstellen, een abstractielaag per merk, de stroominterface
en de melding aan de monteur uit T7, en overal "onbekend" tonen waar niet gemeten is.

## 2b. Wat de functiekaart opleverde

Ik heb alle functies van de agent, de server, het dashboard, het beheer, de simulator en de scripts laten inventariseren
(neryx `c4df0cb`): wat het doet, of het standaard aan staat, welke tests er zijn, en op welke situatie het is afgesteld. De
kaart staat in de dzt-roadmap (`internal/neryx-functiekaart.md`). Twaalf punten daaruit heb ik langs dezelfde vier vragen
gelegd. Geen daarvan is een nieuw vraagstuk; ze maken de bestaande sterker of zijn gewoon werk.

**Wat het zegt over de vraagstukken:**

1. **T1 (toestand die klopt).** Op de server lopen bij elke meting twee volledige meldingspaden naast elkaar: het oude
   (alert, ticket, mail) en het nieuwe (incident, app, push). Ze beoordelen dezelfde storing met andere regels: een camera
   die niet opneemt is in het ene direct rood en in het andere pas na twee peilingen; of een site stil is, wordt op drie
   plekken met drie drempels bepaald. De schermen lezen verschillende paden. Er is nu dus niet één toestand per camera. Dat
   hoort in de uitgangssituatie van T1. Het samenvoegen zelf is gewoon werk, en een voorwaarde voor de proef.
2. **T2 (herstel).** Geen enkele actie die iets wijzigt, is ooit automatisch tegen een echt systeem getest. En er zijn
   gevallen waarin de nameting niets bewijst: een soort nameting die de agent niet kent, levert "ok" op, en een PoE-actie
   meldt bij een fout "overgeslagen", nooit "mislukt". De proef van T2 moet alle herstelacties dekken.
3. **"Neemt de camera echt op".** De herkenning van opnameregels is volgens het commentaar nagegaan op de regels van één
   klant, en getest met bedachte voorbeelden.
4. **T7 (waar en waardoor).** De negentien ingebouwde regels komen bijna allemaal uit één incident bij één klant, met een
   drempel die daar klopte. Die klant staat 42 keer in 19 bestanden van de code. De proef moet laten zien dat een oorzaak
   ook op een tweede opstelling wordt herkend.
5. **"Uitlezen binnen grenzen".** De modus met de agent naast de recorder is niet af: een deel van de metingen gaat stil
   over de pc ernaast in plaats van over de recorder.

**Een patroon dat overal terugkomt:** veel van wat werkt, werkt in één situatie. Zeker zes plekken lezen alleen Engelse
uitvoer van Windows (ping, tijd, licentie, de ernst van gebeurtenissen, het omzetten van gebeurtenissen); alle acties op
camera's zijn alleen Axis; de switch alleen Cisco; en geen enkele automatische test draait tegen een echte XProtect. De zin
"Neryx ondersteunt alle XProtect-versies vanaf 2020" in onze eigen documentatie heeft geen testbewijs. Het herbouwen op
bronnen die niet van de taal afhangen, zie ik als gewoon werk.

**Wat ik als bruikbare basis zie** (de delen met de meeste en de echtste tests): het nieuwe meldingspad (regels als
gegevens, de levensloop van een incident), inloggen en de afscherming per organisatie, het pseudonimiseren, de toestemming
van de klant met het logboek, en het ondertekenen van uitgaven van de agent.

**Wat er alleen in naam is:** de playbooks worden in productie nooit geladen (zie vraag 1), de integrator kan niet inloggen
(zie vraag 7), en de tijd van camera's wordt alleen in tests gemeten (zie vraag 5).

**Zes dingen die los van de WBSO aandacht vragen.** Ik heb ze zelf in de code nagelezen; getest is er niets.

1. Een klant met toegang tot de eigen site kan een herstart van een service op zijn recorder klaarzetten en "Fix Now"
   gebruiken: er is geen controle op rol of toestemming.
2. Een uitgeschakelde gebruiker houdt toegang tot zijn toegangsbewijs verloopt (hooguit een uur).
3. Op de agent staat de shell op afstand standaard aan, als SYSTEM, en worden ongetekende scriptbundels aanvaard. Het
   installatiescript controleert van een uitgave alleen de sha256, niet de handtekening. Aan de serverkant staat de functie
   standaard uit.
4. De tien achtergrondtaken van de server draaien zonder toezicht; stopt er een, dan merkt niemand het. De functie die
   daarop moet letten, is geschreven maar wordt niet gebruikt.
5. "Failover voor opname ingericht" krijgt in de agent en op de server de waarde van die voor de Management Server. Het
   scherm voor failover kan dus iets anders zeggen dan er is.
6. In het oude meldingspad telt een ontbrekende meting als 0 en een ontbrekend cameraveld als "in orde". Een agent die
   niet kan meten, levert dan "gezond" op.

**[INVULLEN: wil ik deze zes in deze mail, of apart en eerder? De eerste twee zou ik niet laten wachten. Wie pakt ze op?]**

**De back-up.** Volgens de README van neryx is het toegangsbewijs voor de opslag van de back-up nog aan te maken (dat ligt
volgens de README bij jou), en er komt geen waarschuwing als de back-up mislukt. Ik ga op de server nakijken of hij loopt.
**[INVULLEN: is het toegangsbewijs aangemaakt, en waar staat de sleutel om een back-up terug te lezen? Volgens de README
alleen bij Amine.]**

## 3. Je vragen

1. **Runbook-motor en de negen playbooks.** De lijst klopt precies (40 playbooks, 31 uit, negen aan). Maar ze worden niet
   meteen actief als de motor aan gaat. Er zijn meer drempels: de schakelaar in de database moet ook aan; de playbooks komen
   alleen in de database via `sync_library`, en die wordt in productie nergens aangeroepen; het automatisch starten gebeurt
   vanuit de AI-analyse, die zelf uit staat; stappen van risicoklasse R2 (herstart, PoE, een service herstarten) wachten op
   goedkeuring; en er gelden maxima van 20 runs per site per dag en 6 uur afkoeltijd per camera. Wat er in de
   productiedatabase staat, heb ik niet gezien. **[INVULLEN: nakijken op de server, of laten staan als open punt]**
   Mijn voorstel: de motor bij geen enkele klant aanzetten voordat de punten uit 1.9 zijn opgelost, en ook de drie acties
   van het type "uit, wachten, aan" die een camera uit kunnen laten staan als de verbinding halverwege wegvalt
   (zie vraag 2 en 3). **[INVULLEN: sta ik achter deze voorwaarde, en wil ik dit zo hard stellen?]**
   Nog twee dingen uit de functiekaart. Ik heb in de hele repo gezocht: `sync_library` wordt alleen in tests aangeroepen,
   niet bij het opstarten en niet bij het uitrollen. En het automatisch starten kiest een playbook op de naam die het
   AI-model aan een bevinding geeft; de drie aan-staande playbooks voor bevindingen uit de healthcheck (pb-02, pb-04 en
   pb-11) kunnen daardoor nooit vanzelf starten, alleen via "Fix Now".
2. **Camera herstarten.** `vapix_restart` is alleen Axis; bij een ander merk is de uitkomst "skipped". Er is geen
   ONVIF-herstart; ONVIF wordt alleen gebruikt om te lezen. `vms_camera_cycle` herstart de camera niet: het zet het
   camera-item in Milestone uit en na twee seconden weer aan, alleen voor het eerste kanaal van de hardware. Gaat het
   tussen die twee stappen mis, dan blijft de camera uit staan. En bij een apparaat met meerdere kanalen kiest het het
   eerste kanaal, niet per se de camera met de storing (zie 1.9). De derde route is de PoE-poort (zie 3).
   **[INVULLEN: mijn voorstel voor andere merken: ONVIF, of per merk een eigen route?]**
3. **`set_poe`.** In de code is geen test op een echte switch terug te vinden. Het spreekt alleen de opdrachten van Cisco
   IOS; Hirschmann komt nergens voor. Het leest het antwoord van de switch niet en loopt in productie nu nooit (zie 1.2).
   Het bewaart van een poort alleen het laatste getal en controleert niet of de poort een uplink is (zie 1.9). De twee
   acties `reboot_camera_poe` en `cycle_switchport` doen in de code precies hetzelfde, en het uitlezen van de MAC-tabel
   van de switch staat standaard uit.
   "De A10" is volgens mij geen apparaat: A10 is het nummer van dit probleem in de inventaris van v1 (switchpoorten en PoE,
   faalde op Sea Huntress). **[INVULLEN: klopt dat, of bedoel je een switch?]**
4. **Listener op de Event Server.** Klopt: die is er niet in neryx, er wordt elke 120 seconden gepeild. De lus van
   5 seconden bestaat, maar volgt alleen de Windows-services van Milestone. Er is wel een listener in de Smart Client-plugin
   van de Client Guardian; die is niet met neryx verbonden.
5. **Tijd van camera's.** `check_camera_time_offset` wordt inderdaad alleen in tests aangeroepen. `vapix_time_check` draait
   ook niet in productie: het is alleen een stap in playbook pb-05, en dat staat uit. Wat wel draait: het dagelijkse
   healthcheck-script meet via ONVIF de tijd van hoogstens zes camera's.
6. **DZT-12 en DZT-17.** Wat er nu is: `certs.py` meet de vervaldatum van camera's en de Mobile Server, zonder controle van
   de keten of de hostnaam, zonder de Management en Recording Server, en zonder vernieuwen. `raid.py` leest schijven, pools,
   SMART en Windows-events; de toestand van de array zelf ontbreekt (op een schip gaf het hulpprogramma een fout).
   **[INVULLEN: wat de twee tickets daar precies aan toevoegen; eerst DZT-12 en DZT-17 in het portaal lezen]**
7. **Multi-tenant en integrators.** Neryx is niet single-tenant: er is al een model voor organisaties met de soorten
   "client" en "integrator", en de afscherming per organisatie zit op de meeste plekken. Wat ontbreekt: integrators kunnen
   nu helemaal niet inloggen (alleen admin, technician en client), en de TOTP-login geldt alleen voor admin en technician
   op het publieke operatoradres. De instellingen van de motor zijn nog voor de hele vloot, niet per organisatie. Een
   integrator-organisatie is ook niet aan te maken of aan een klant te koppelen zonder rechtstreeks in de database te
   werken. Dezelfde TOTP-login als de operator-app kan dus nu niet. Wat er gebouwd moet worden: inloggen voor integrators
   met tweede factor, het aanmaken en koppelen van organisaties, instellingen per organisatie, en een keuze wat een
   integrator mag met toegang op afstand en goedkeuringen. Voor de WBSO zie ik dit als gewoon ontwikkelwerk.
   **[INVULLEN: mijn inschatting van de omvang; eerst van jou horen wat een integrator moet kunnen: alleen meekijken, of
   ook ingrijpen? Zie mijn taak in dzt-personal/neryx/taken.md]**
8. **DZT-21, sabotage.** De peiling is niet genoeg (zie 1.3): de melding sluit vanzelf na tien minuten, per camera blijft
   één soort gebeurtenis over, en een gemiste peiling is een gemiste gebeurtenis. T1 is dus nodig. Maar let op: sabotage is
   een melding zonder toestand, en juist die kan Milestone na een langere onderbreking niet teruggeven (zie 1.5). Het is
   daarmee een goed testgeval voor T1.
9. **Server Guardian en Client Guardian.** **[INVULLEN: stand van de draft-PR's en de test op Windows als SYSTEM; heb ik
   ze al gelezen?]** De koppeling van de Client Guardian moet opnieuw voor de Python-neryx: de bestaande patch is gemaakt
   voor firstmate-v3 en wijzigt alleen C#-bestanden. De afspraken over de bestanden die de Guardian schrijft, zijn wel te
   hergebruiken.
10. **PGZ-spike (DZT-47).** In de repos staat hier geen code en geen uitkomst over. Uit de documentatie: het hoeft niet via
    de Configuration API of de MIP SDK; het kan volgens een medewerker van Milestone ook via de REST API (zie 1.6). Dat heb
    ik niet getest. In de spike zou ik vooral meten wat er gebeurt als je vaak schakelt, en wat een masker doet met
    bewegingsdetectie (onder een permanent masker is er geen bewegingsdetectie).
    **[INVULLEN: wie het serviceaccount maakt; is er een testopstelling waarop dit vóór 18 december kan; moet het afgedekte
    beeld voorgoed weg zijn (permanent masker) of mag iemand met rechten het later zien (opheffbaar masker)?]**
11. **T3, T4, T5.** T3: in neryx wordt nergens de tijd van een beeld gelezen; alleen de Client Guardian doet dat, via het
    beeld dat de Smart Client toont. T4: het haalbaarheidsrapport heb ik in geen van de repos gevonden; waar staat het?
    Voor de box zie 1.8. T5: de buffer heeft nu geen limiet; de functie om op te ruimen bestaat maar wordt nooit
    aangeroepen.

## 4. De interne versie: drie correcties

1. "Productie is single-tenant" klopt niet (zie vraag 7).
2. "Python-agent 0.7.1 […] draait": 0.7.1 is nog niet uitgerold; dat staat als taak op mijn naam (PRO-1303).
3. "PoE […] faalde op een schip (A10)": zie vraag 3.

Het bestand `open-vragen-losseny.md` waar de interne versie naar verwijst, is niet met mij gedeeld. Ik neem aan dat het de
vragen uit je mail zijn.

## 5. Voor de WBSO: vijf punten om te beslissen

1. **Tien is te veel voor één jaar en één persoon.** Alleen uren die echt aan S&O worden besteed, tellen. We moeten kiezen
   welke van de tien in 2027 werkelijk worden opgepakt. Mijn voorstel om mee te beginnen: de vier die in het document al
   in 2027 staan (T1, T2, T3, T8), plus "neemt de camera echt op" en "service draait maar doet niets", omdat T2 die twee
   nodig heeft voor de nameting. T2 is door het deel vooraf wel groter geworden dan in het document. **[INVULLEN: klopt dit voorstel met wat ik zelf wil en kan in 2027, naast ISO 27001 en
   klantwerk? Hoeveel uur per week?]**
2. **Twee tijdlijnen.** Naar SubVice gaat drie jaar, intern plannen we alles in 2027. Een aanvraag geldt per kalenderjaar
   en moet het werk van dat jaar bevatten; werk dat niet is aangevraagd, telt niet. We moeten één planning kiezen voordat
   SubVice de aanvraag schrijft. Dat speelt het sterkst bij T7: dat vind ik een geldig vraagstuk, maar het staat in 2028.
3. **Het woord "prototype".** Ik heb de regel in de handleiding nagelezen (p. 7, 10 en 35). Iets wat bij klanten kan
   draaien, telt als prototype "met gebruikerswaarde", ook als er niet voor betaald wordt. Dan tellen de bouwuren niet, wel
   het testen om het werkingsprincipe aan te tonen. De omslag zegt nu "Uitgangssituatie: Prototype", terwijl Neryx bij drie
   klanten draait. Ik zou dit aan Thomas voorleggen voordat het woord in de aanvraag komt. De testaanpak per vraagstuk is
   juist het werk dat telt, dus de inhoud is goed; het gaat om de formulering.
4. **Wie het knelpunt oplost.** Bij alle acht staat mijn naam. Ik pak ze in principe op, tenzij wij anders afspreken. De
   handleiding is streng over code die met AI wordt gegenereerd (p. 35): we moeten kunnen uitleggen welke code een
   medewerker zelf schrijft. Per vraagstuk moeten we dat vastleggen.
5. **Klantnamen.** In de versie voor SubVice staan er geen; dat is goed. In mijn input aan Thomas houd ik dat ook zo.

## 6. Wat ik van jou nodig heb

1. Jouw oordeel over de drie twijfelgevallen in deel 2, vooral T4, en over de drie ideeën: WBSO, of gewoon werk?
2. Of de vijf vraagstukken die niet in het document staan erin mogen, of T2 verbreed mag worden met het deel vooraf, en
   welke van de tien in de aanvraag voor 2027 gaan.
3. Wie het werk doet in 2027 en hoeveel uur per persoon (alleen medewerkers in dienst; stagiairs tellen niet).
4. Of we starter zijn en of er eerder WBSO is aangevraagd (via de boekhouder).
5. Het haalbaarheidsrapport van het maritieme project (T4), en welke edities van XProtect de klanten van de box hebben.
6. Welke versies van XProtect er bij klanten draaien (voor T1: hervatten bestaat pas vanaf 2023 R3).
7. Of SubVice een machtiging heeft om namens ons in te dienen; 20 december is een zondag, dus praktisch is vrijdag
   18 december de laatste dag.
8. Wat we op 2 december bij het eten hebben afgesproken, voor zover dat nog nergens staat.
9. Wat je met de zes punten uit deel 2b wilt, en of het toegangsbewijs voor de back-up is aangemaakt.
10. Of je het eens bent met wat ik als bruikbare basis zie (deel 2b); dat bepaalt waar we mee beginnen.

Zullen we dit deze week een half uur doornemen? Dan kan het daarna naar Thomas. De uitwerking per vraagstuk, met de
plekken in de code en de proef die ik voor me zie, staat in de dzt-roadmap onder `wbso/knelpunten/`.

Groet,
Losseny
