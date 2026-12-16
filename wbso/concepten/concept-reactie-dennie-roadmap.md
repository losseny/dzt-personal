# Concept: reactie aan Dennie op de Neryx-roadmap (technische check vóór SubVice)

- **Wat het is:** een conceptantwoord op de mail van Dennie van 4 december 2026 ("Neryx-roadmap definitief: technische
  check vóór SubVice"). **Niet verstuurd.** Geschreven door Claude in de naam van Losseny, op zijn verzoek (4 december
  2026: *"schrijf een conceptreactie aan dennie in dzt-personal. doen we alvast voor later"*).
- **Termijn van Dennie:** uiterlijk woensdag 9 december 2026; daarna gaat het naar Thomas (SubVice).
- **Waar het op steunt:** de twee PDF's op Drive (gelezen op 4 december 2026), en de controle in de code van neryx
  (commit `c4df0cb`) en neryx-client-guardian (`4e63410`). De uitwerking met vindplaatsen staat in
  `~/Projects/roadmap/internal/overleg-dennie-subvice.md` §7.2 en §7.5.
- **Vóór het versturen zelf doen:**
  1. Alles tussen **[INVULLEN: …]** invullen; dat zijn de punten die niet uit de code te halen zijn.
  2. Nagaan of je achter elke uitspraak staat: de antwoorden komen uit een controle van de code door Claude, en het is
     jouw naam die eronder staat. De opvallendste punten heeft Claude zelf in de code nagelezen; de rest komt van een agent.
  3. De toon en de lengte aanpassen aan hoe jij Dennie schrijft.
  4. Beslissen of deel 5 (de WBSO-punten) in deze mail hoort of in een gesprek.

---

**Aan:** Dennie
**Onderwerp:** Re: Neryx-roadmap definitief: technische check vóór SubVice

Hoi Dennie,

Ik heb beide versies gelezen en je vragen in de code nagelopen (neryx `c4df0cb`). Kort vooraf: de versie voor SubVice zit
goed in elkaar. Elk vraagstuk scheidt wat bekend is van wat nieuw is, en de uitgangssituatie klopt met de code. Hieronder
wat ik zou aanpassen, wat ik mis, en de antwoorden op je vragen. Onderaan staat wat ik nog van jou nodig heb.

## 1. Klopt het technisch, en wat moet eruit? (versie voor SubVice)

1. **T3, "Geen enkel bestaand signaal geeft dit onderscheid".** De Smart Client-plugin van de Client Guardian meet al per
   tegel of de tijd van het beeld nog verandert, en sluit een geminimaliseerd venster en een offline camera uit. Dat is
   bestaande kennis en hoort bij de uitgangssituatie. Wat nieuw is: het vaststellen aan de serverkant, zonder dat er een
   werkplek naar de camera kijkt. Zo zou ik het ook opschrijven, anders lijkt het alsof het meetprincipe er al is.
2. **Uitgangssituatie, "het schakelen van een PoE-poort [werkt] alleen voor één switchfamilie".** "Werkt" is te sterk. De
   code kent alleen de opdrachten van Cisco IOS, leest het antwoord van de switch niet (meldt dus altijd "gelukt"), en loopt
   in productie nooit, omdat de inloggegevens van de switch niet worden meegegeven. Ik zou schrijven "bestaat alleen voor
   één switchfamilie en is niet in het veld beproefd". Het is ook een goed voorbeeld bij T2 van "de opdracht gaf geen fout".
3. **T1, "een mislukte aanroep geeft een lege waarde in plaats van een fout".** Dat klopt maar half: de agent meldt dan wel
   dat het VMS onbereikbaar is. Een beter voorbeeld is sabotage: de agent vraagt bij elke peiling de gebeurtenissen van de
   laatste tien minuten op. De melding sluit daardoor vanzelf na ongeveer tien minuten, ook als de camera nog afgedekt is,
   en een fout in de opvraging wordt stil "geen sabotage".
4. **T2, testaanpak: "daarna per klantlocatie apart aanzetten".** Dat is uitrollen. Voor de WBSO eindigt het project als het
   werkingsprincipe is aangetoond; ik zou de test bij de testopstelling laten eindigen en het aanzetten bij klanten bij het
   gewone ontwikkelwerk zetten.
5. **T8, "Wat er nieuw is".** Een lus die de bedoelde stand gelijktrekt en een journaal met een hashketen zijn bekende
   technieken. Het echte knelpunt staat nu onder "onzekerheid": of een masker aan en uit kan zonder gat in de opname. Ik zou
   dat naar voren halen. Of het meer is dan het aansturen van een bestaande API, weten we pas na de spike.
6. **T5, de QR-code.** Ondertekenen en compact coderen zijn bekend. Sterker voor T5 is iets wat er nu niet in staat: na een
   verbindingsuitval stuurt de agent eerst de nieuwste meting en daarna de oude, en de server behandelt elke meting als
   "nu". De toestand klopt dan niet meer. Dat is een echt probleem voor schepen.
7. **T1, oplossingsrichtingen.** In ons eigen ontwerp van augustus staat een tweede route naast de MIP SDK: de Events & State
   WebSocket van Milestone (vanaf 2023 R3). Die zou ik noemen, en we moeten nagaan of die het verlies zelf al oplost.

## 2. Mis ik een vraagstuk, of kan iets concreter?

1. **Wat ik mis: een camera die "Recording" meldt maar niet opneemt.** In de code staat een geval van een klant waar 88
   camera's online en "Recording" waren volgens alles wat Milestone zelf biedt, terwijl 18 al 25 uur tot ruim 5 dagen niets
   hadden weggeschreven en 7 nog nooit iets hadden opgenomen. Wat een camera moet opnemen, hangt af van de regels in
   Milestone, en die zijn niet in bruikbare vorm op te vragen. Dit is het sterkste veldvoorbeeld dat we hebben. Ik zou het
   toevoegen, als eigen vraagstuk of als onderdeel van T1.
   **[INVULLEN: herken ik dit zelf, en wil ik dit in 2027 oppakken?]**
2. **T7 kan concreter met wat we al zagen:** ping zegt op een lokaal netwerk bijna niets, het beheer van een switch kan dood
   zijn terwijl de camera's werken, en een camera met een afwijkende klok lijkt dood terwijl hij gewoon pingt. Dat zijn de
   tegenstrijdige signalen waar de diagnose uit moet komen.
3. **T2 kan concreter:** `vms_camera_cycle` klinkt als een herstart, maar zet alleen het camera-item in Milestone uit en
   aan (zie vraag 2 hieronder). Een stap kan dus "gelukt" zijn zonder dat er iets met de camera is gebeurd.
4. **[INVULLEN: eigen punten: waar verwacht ik zelf vast te lopen bij het coderen en testen?]** Dit is ook wat Thomas op
   2 december vroeg.

## 3. Je vragen

1. **Runbook-motor en de negen playbooks.** De lijst klopt precies (40 playbooks, 31 uit, negen aan). Maar ze worden niet
   meteen actief als de motor aan gaat. Er zijn meer drempels: de schakelaar in de database moet ook aan; de playbooks komen
   alleen in de database via `sync_library`, en die wordt in productie nergens aangeroepen; het automatisch starten gebeurt
   vanuit de AI-analyse, die zelf uit staat; stappen van risicoklasse R2 (herstart, PoE, een service herstarten) wachten op
   goedkeuring; en er gelden maxima van 20 runs per site per dag en 6 uur afkoeltijd per camera. Wat er in de
   productiedatabase staat, heb ik niet gezien. **[INVULLEN: nakijken op de server, of laten staan als open punt]**
2. **Camera herstarten.** `vapix_restart` is alleen Axis; bij een ander merk is de uitkomst "skipped". Er is geen
   ONVIF-herstart; ONVIF wordt alleen gebruikt om te lezen. `vms_camera_cycle` herstart de camera niet: het zet het
   camera-item in Milestone uit en na twee seconden weer aan, alleen voor het eerste kanaal van de hardware. De derde route
   is de PoE-poort (zie 3). **[INVULLEN: mijn voorstel voor andere merken: ONVIF, of per merk een eigen route?]**
3. **`set_poe`.** In de code is geen test op een echte switch terug te vinden. Het spreekt alleen de opdrachten van Cisco
   IOS; Hirschmann komt nergens voor. Het leest het antwoord van de switch niet en loopt in productie nu nooit (zie 1.2).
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
   op het publieke operatoradres. De instellingen van de motor zijn nog voor de hele vloot, niet per organisatie.
   **[INVULLEN: mijn inschatting van de omvang]**
8. **DZT-21, sabotage.** De peiling is volgens mij niet genoeg (zie 1.3): de melding sluit vanzelf na tien minuten, per
   camera blijft één soort gebeurtenis over, en een gemiste peiling is een gemiste gebeurtenis. Dit is een goed voorbeeld
   waarom T1 nodig is. **[INVULLEN: ben ik het hiermee eens?]**
9. **Server Guardian en Client Guardian.** **[INVULLEN: stand van de draft-PR's en de test op Windows als SYSTEM; heb ik
   ze al gelezen?]** De koppeling van de Client Guardian moet opnieuw voor de Python-neryx: de bestaande patch is gemaakt
   voor firstmate-v3 en wijzigt alleen C#-bestanden. De afspraken over de bestanden die de Guardian schrijft, zijn wel te
   hergebruiken.
10. **PGZ-spike (DZT-47).** In de repos staat hier geen code en geen uitkomst over.
    **[INVULLEN: Configuration API of MIP SDK, en wie het serviceaccount maakt; of: dat weet ik pas na de spike]**
11. **T3, T4, T5.** T3: in neryx wordt nergens de tijd van een beeld gelezen; alleen de Client Guardian doet dat, via het
    beeld dat de Smart Client toont. T4: het haalbaarheidsrapport heb ik in geen van de repos gevonden; waar staat het?
    T5: de buffer heeft nu geen limiet; de functie om op te ruimen bestaat maar wordt nooit aangeroepen.

## 4. De interne versie: drie correcties

1. "Productie is single-tenant" klopt niet (zie vraag 7).
2. "Python-agent 0.7.1 […] draait": 0.7.1 is nog niet uitgerold; dat staat als taak op mijn naam (PRO-1303).
3. "PoE […] faalde op een schip (A10)": zie vraag 3.

Het bestand `open-vragen-losseny.md` waar de interne versie naar verwijst, is niet met mij gedeeld. Ik neem aan dat het de
vragen uit je mail zijn.

## 5. Voor de WBSO: vier punten om te beslissen

1. **Twee tijdlijnen.** Naar SubVice gaat drie jaar, intern plannen we alles in 2027. Een aanvraag geldt per kalenderjaar
   en moet het werk van dat jaar bevatten; werk dat niet is aangevraagd, telt niet. We moeten één planning kiezen voordat
   SubVice de aanvraag schrijft.
2. **Het woord "prototype".** Ik heb de regel in de handleiding nagelezen (p. 7, 10 en 35). Iets wat bij klanten kan
   draaien, telt als prototype "met gebruikerswaarde", ook als er niet voor betaald wordt. Dan tellen de bouwuren niet, wel
   het testen om het werkingsprincipe aan te tonen. De omslag zegt nu "Uitgangssituatie: Prototype", terwijl Neryx bij drie
   klanten draait. Ik zou dit aan Thomas voorleggen voordat het woord in de aanvraag komt. De testaanpak per vraagstuk is
   juist het werk dat telt, dus de inhoud is goed; het gaat om de formulering.
3. **Wie het knelpunt oplost.** Bij alle acht staat mijn naam. De handleiding is streng over code die met AI wordt
   gegenereerd (p. 35): we moeten kunnen uitleggen welke code een medewerker zelf schrijft. Per vraagstuk moeten we dat
   vastleggen. **[INVULLEN: welke vraagstukken ik in 2027 echt zelf oppak, en hoeveel tijd ik daarvoor heb naast ISO 27001
   en klantwerk]**
4. **Klantnamen.** In de versie voor SubVice staan er geen; dat is goed. In mijn input aan Thomas houd ik dat ook zo.

## 6. Wat ik van jou nodig heb

1. Wie het werk doet in 2027 en hoeveel uur per persoon (alleen medewerkers in dienst; stagiairs tellen niet).
2. Of we starter zijn en of er eerder WBSO is aangevraagd (via de boekhouder).
3. Welke vraagstukken in de aanvraag voor 2027 gaan.
4. Het haalbaarheidsrapport van het maritieme project (T4).
5. Of SubVice een machtiging heeft om namens ons in te dienen; 20 december is een zondag, dus praktisch is vrijdag
   18 december de laatste dag.
6. Wat we op 2 december bij het eten hebben afgesproken, voor zover dat nog nergens staat.

Zullen we dit deze week een half uur doornemen? Dan kan het daarna naar Thomas.

Groet,
Losseny
