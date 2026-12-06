# Mail 3 van 3 (concept): de technische check en de antwoorden op de elf vragen

- **Wat het is:** een concept voor het antwoord op de mail van Dennie van 4 december 2026, 14:17 ("Neryx-roadmap definitief:
  technische check vóór SubVice"): wat er technisch niet klopt in het document, en de antwoorden op zijn elf vragen.
  ~~**Niet verstuurd.**~~ **Verstuurd op 6 december 2026** aan Dennie, vanuit het Gmail-concept, door Claude op verzoek
  van Losseny (*"alle mails kan je versturen"*). Geschreven door Claude in de naam van Losseny, op 5 december 2026. De beslissingen over de WBSO
  staan in mail 2; de fouten en de back-up in mail 1.
- **Waar het op steunt:** de controle in de code van neryx (commit `c4df0cb`) en neryx-client-guardian (`4e63410`):
  `~/Projects/roadmap/internal/overleg-dennie-subvice.md` §7.2, `internal/neryx-functiekaart.md` en
  `internal/client-guardian-functiekaart.md`; documentatie van Milestone (bronnen B35, B36, B37 in de roadmap).
  **De code is gelezen, niet getest; de uitspraken over Milestone komen uit documentatie.**
- **Bijgewerkt later op 5 december 2026:** vraag 6 ingevuld met wat de tickets DZT-12 en DZT-17 in het portaal zeggen (opgezocht door
  Claude via de koppeling); vraag 9 aangevuld met wat de mail van 2 december zegt.
- **Ingevuld na de antwoorden van Losseny** (5 december 2026): vraag 1 (open punt, *"dat kijk ik na"*) en vraag 9 (*"zet dat ik de
  draft morgen oppak"*). **Let op: "morgen" is zondag 6 december 2026; pas het woord aan als je de mail op een andere dag
  verstuurt.**
- **Ingevuld op 6 december 2026** (Losseny: *"ja zet die zin erin"*, twee keer): vraag 2 (voorstel ONVIF, per merk een eigen
  route, PoE als laatste middel), vraag 3 (gewone vraag aan Dennie over "de A10") en vraag 7 (raming van 80 tot 160 uur; **dat
  getal is een raming van Claude** uit `internal/neryx-urenraming.md`, door Losseny overgenomen).
- **Gewijzigd op 6 december 2026** (Losseny: *"pas morgen aan naar na maandag samen met sherpa"*): vraag 9 zegt nu "maandag
  op, samen met het werk voor Sherpa" in plaats van "morgen" (eerst stond er "na maandag"; gecorrigeerd door Losseny op
  6 december 2026: *"ik pak het maandag op en niet na maandag"*;verduidelijkt door Losseny op 6 december 2026: *"maak er samen
  met het werk voor sherpa van"*). De waarschuwing over "morgen" hierboven vervalt daarmee. Maandag is
  7 december 2026.
- **Ingevuld op 6 december 2026** (Losseny: *"ja zet die zin erin als vragen aan dennie"*): vraag 10, de drie punten als vragen
  aan Dennie. Er staan geen invulplekken meer in deze mail.
- **Vóór het versturen zelf doen:** nagaan of je achter elk antwoord staat:
  jouw naam staat eronder.
- **Termijn van Dennie:** woensdag 9 december 2026.
- **Aangepast op 6 december 2026** (Losseny: *"dennie is vanaf vandaag op zakenreis dus als we iets met hem doornemen of hij
  zelf dingen moet doornemen of bevesten zal het waarschijlijk zijn wanneer hij tijd heeft of wanneer hij terug is"*;
  Claude schreef de zinnen, voorstel, door Losseny na te lezen): "maandag" is nu "maandag 7 december"; bij vraag 8 verwijst de zin nu naar "punt 2 van de aanpassingen"
  (verduidelijking van Claude).

---

**Aan:** Dennie
**Onderwerp:** Re: Neryx-roadmap definitief: technische check vóór SubVice

Hoi Dennie,

Hieronder de technische check en de antwoorden op je vragen. Ik heb de code gelezen (neryx `c4df0cb`), niet getest. De
vragen over welke vraagstukken, welke planning en welke tekst staan in mijn andere mail.

## Wat ik in het document voor SubVice zou aanpassen

1. **Uitgangssituatie: "het schakelen van een PoE-poort [werkt] alleen voor één switchfamilie".** "Werkt" is te sterk. De
   code kent alleen de opdrachten van Cisco, leest het antwoord van de switch niet (meldt dus altijd "gelukt") en loopt in
   productie nooit, omdat de inloggegevens van de switch niet worden meegegeven. Ik zou schrijven: "bestaat alleen voor één
   switchfamilie en is niet in het veld beproefd".
2. **T1: het voorbeeld.** "Een mislukte aanroep geeft een lege waarde" klopt maar half. Een beter voorbeeld is sabotage: de
   melding sluit vanzelf na ongeveer tien minuten, ook als de camera nog afgedekt is.
3. **T1: wat Milestone zelf al doet.** Vanaf XProtect 2023 R3 hervat Milestone een onderbroken verbinding als dat binnen 30
   seconden gebeurt. Dat moet erin als uitgangssituatie. Daarna is er geen melding van wat er gemist is, zijn er geen
   volgnummers, en geeft Milestone de toestand alleen terug voor meldingen die een toestand hebben (sabotage dus niet).
4. **T2: "daarna per klantlocatie apart aanzetten".** Dat is uitrollen. Voor de WBSO eindigt het project als het
   werkingsprincipe is aangetoond.
5. **T2: het deel vóór de actie ontbreekt.** Een budget voor herstarts is een bekende techniek en ligt er al. Wat er niet
   ligt: bepalen wat een actie raakt. In de code vond ik vier plekken waar een actie meer kan raken dan bedoeld (zie vraag
   2 en 3).
6. **T3: "Geen enkel bestaand signaal geeft dit onderscheid".** De plugin van de Client Guardian meet per tegel of er een
   nieuw beeld binnenkomt. Dat is een eerste poging, en hij meet wat de Smart Client aangeleverd krijgt, niet wat er op het
   scherm staat. Tegels met echt camerabeeld zijn volgens de eigen documentatie nooit getest. Ik zou T3 beschrijven als twee
   helften: de meting aan de serverkant, en vaststellen dat de operator een lopend beeld ziet.
7. **T8: wat er nieuw is.** De lus en de hashketen zijn bekende technieken. Het schakelen van een masker kan volgens een
   medewerker van Milestone ook via de REST API. Wat sterk is: Milestone waarschuwt zelf voor overbelasting als je maskers
   vaak wijzigt.
8. **T4: de box.** Milestone biedt meer dan ik dacht: de Failover Recording Server is per camera in te stellen (alleen in
   Expert en Corporate), en voor het gat bij het overnemen verwijst Milestone naar opslag in de camera (vanaf
   Professional+). Opnames van een ander apparaat rechtstreeks in de database schrijven kan niet. Welke edities hebben de
   klanten waarvoor de box bedoeld is?

## Je vragen

1. **Runbook-motor en de negen playbooks.** De lijst klopt (40 playbooks, 31 uit, negen aan). Ze worden niet meteen actief
   als de motor aan gaat. De playbooks komen alleen in de database via `sync_library`, en dat wordt in de hele repo alleen
   in tests aangeroepen. De schakelaar in de database moet ook aan. Het automatisch starten kiest een playbook op de naam die
   het AI-model aan een bevinding geeft, en de AI-analyse staat uit; de drie playbooks voor bevindingen uit de healthcheck
   (pb-02, pb-04, pb-11) kunnen daardoor nooit vanzelf starten. Stappen met een herstart wachten op goedkeuring, en er
   gelden maxima per dag. Wat er in de productiedatabase staat, heb ik niet gezien; dat kijk ik na.
2. **Camera herstarten.** `vapix_restart` is alleen Axis; bij een ander merk is de uitkomst "skipped". Er is geen herstart
   via ONVIF. `vms_camera_cycle` herstart de camera niet: het zet het camera-item in Milestone uit en na twee seconden weer
   aan. Gaat het daartussen mis, dan blijft de camera uit staan. Bij een apparaat met meerdere kanalen kiest het het eerste
   kanaal, niet per se de camera met de storing.
   Mijn voorstel: ONVIF als algemene route voor andere merken, met per merk een eigen route waar dat niet werkt, en PoE
   als laatste middel. Of ONVIF dit bij onze merken ondersteunt, moet ik nog nagaan.
3. **`set_poe`.** In de code is geen test op een echte switch te vinden. Het kent alleen Cisco; Hirschmann komt nergens
   voor. Het leest het antwoord van de switch niet. Het bewaart van een poort alleen het laatste getal (poort 7 op de
   eerste en op de tweede switch in een stapel zijn dan dezelfde) en controleert niet of een poort een uplink is. De twee
   acties `reboot_camera_poe` en `cycle_switchport` doen precies hetzelfde. "De A10" is volgens mij geen apparaat: A10 is het
   nummer van dit probleem in de inventaris van v1.
   Klopt dat, of bedoel je een switch?
4. **Listener op de Event Server.** Klopt: die is er niet in Neryx; er wordt elke 120 seconden gepeild. De lus van 5
   seconden volgt alleen de Windows-services. De plugin van de Client Guardian luistert wel, met de oudere interface, die
   volgens Milestone niet kan hervatten.
5. **Tijd van camera's.** `check_camera_time_offset` wordt alleen in tests aangeroepen. `vapix_time_check` is alleen een stap
   in een playbook dat uit staat. Wat wel draait: het healthcheck-script meet de tijd van hoogstens zes camera's.
6. **DZT-12 en DZT-17.** Nu: `certs.py` meet de vervaldatum van camera's en de Mobile Server, zonder controle van de keten
   en zonder vernieuwen; de meting meldt zichzelf altijd als gelukt. `raid.py` leest schijven, pools en SMART; de toestand
   van de array zelf ontbreekt.
   De twee tickets zelf zeggen weinig meer: het zijn allebei losse regels in de backlog van 16 juli 2026, zonder eigenaar
   en zonder uitwerking. DZT-12 ("Certificaat-manager") vraagt om certificaten te *beheren* en te bewaken, dus meer dan de
   vervaldatum meten: het vernieuwen en uitrollen is er nog niet. DZT-17 ("RAID-status monitoren") vraagt om de status in
   het dashboard met een melding bij een array die niet meer gezond is: het uitlezen is er deels, maar de toestand van de
   array zelf en een melding ontbreken (RAID-storingen komen nu alleen als AI-bevinding, en de AI-analyse staat uit). Voor
   de WBSO zie ik beide als gewoon ontwikkelwerk.
7. **Meerdere partijen en integrators.** Neryx is niet single-tenant: er is een model voor organisaties van de soort
   "client" en "integrator", en de afscherming per organisatie werkt. Wat ontbreekt: een integrator kan niet inloggen, een
   integrator-organisatie is niet aan te maken zonder rechtstreeks in de database te werken, en de instellingen gelden voor
   de hele vloot. In de app zijn de schermen voor de integrator alleen prototypes op nagemaakte gegevens. Dezelfde login met
   tweede factor als de operator-app kan dus nu niet.
   Mijn eerste raming is 80 tot 160 uur. De lage kant is als een integrator alleen meekijkt; moet hij ook kunnen ingrijpen
   (toegang op afstand, goedkeuren), dan wordt het meer. Daarom wil ik eerst van jou horen wat een integrator moet kunnen.
8. **DZT-21, sabotage.** De peiling is niet genoeg (zie punt 2 van de aanpassingen hierboven). T1 is nodig, maar let op: sabotage is een melding
   zonder toestand, en juist die geeft Milestone na een langere onderbreking niet terug. Het is een goed testgeval voor T1.
9. **Server Guardian en Client Guardian.**
   Volgens je mail van 2 december staan er twee draft-PR's open (milestone-toolkit #1 en neryx #2); de test van de
   toolkit was 30 van 30, de tests van Neryx waren nog niet gedraaid, en er was niet getest op een echte Windows-server als
   SYSTEM. In de code van neryx op `main` staat de koppeling nog niet.
   De twee draft-PR's pak ik maandag 7 december op, samen met het werk voor Sherpa; daarna laat ik je weten wat ik ervan vind.
   De koppeling van de Client Guardian moet opnieuw voor de Python-versie: de patch is voor een andere codebase, en in Neryx
   leest nu niets de uitvoer van de Client Guardian. De melding "bevroren tegel" bevat ook geen cameranummer.
10. **PGZ-spike (DZT-47).** In de repos staat hier geen code over. Het hoeft niet via de Configuration API of de MIP SDK: het
    kan volgens een medewerker van Milestone ook via de REST API. Niet getest. In de spike zou ik vooral meten wat er gebeurt
    als je vaak schakelt.
    Drie dingen heb ik van jou nodig voordat ik kan beginnen. Wie maakt het serviceaccount? Is er een testopstelling waar
    ik vóór 18 december maskers mag schakelen? En moet het afgedekte beeld voorgoed weg zijn, of mag iemand met rechten het
    later zien? Dat laatste bepaalt welk soort masker we gebruiken.
11. **T3, T4, T5.** T3: in Neryx wordt nergens de tijd van een beeld gelezen; alleen de plugin van de Client Guardian doet
    dat. T4: het haalbaarheidsrapport heb ik in geen van de repos gevonden. T5: de buffer heeft geen limiet; de functie om op
    te ruimen wordt nooit aangeroepen.

## De interne versie: drie correcties

1. "Productie is single-tenant" klopt niet (zie vraag 7).
2. "Python-agent 0.7.1 […] draait": 0.7.1 is nog niet uitgerold; dat staat als taak op mijn naam.
3. "PoE […] faalde op een schip (A10)": zie vraag 3.

Het bestand `open-vragen-losseny.md` waar de interne versie naar verwijst, is niet met mij gedeeld. Ik neem aan dat het de
vragen uit je mail zijn.

De plekken in de code bij elk antwoord staan in de dzt-roadmap (`internal/overleg-dennie-subvice.md` §7.2 en
`internal/neryx-functiekaart.md`).

Groet,
Losseny
