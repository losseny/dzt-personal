# Neryx-roadmap definitief: technische check vóór SubVice (4 december 2026)

- **Wat het is:** mail van Dennie Zaad aan Losseny met het verzoek om twee definitieve versies van de Neryx-roadmap (intern en voor SubVice/WBSO) technisch na te lopen en een lijst technische vragen te beantwoorden. Onder de mail staat de eerdere mail van 2 december 2026 geciteerd.
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Losseny Diaby (losseny@dztechnologies.nl); geen cc.
- **Datum en tijd:** vrijdag 4 december 2026, 14:17 Nederlandse tijd (API: 2026-12-04T13:17:27Z).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Neryx-roadmap definitief: technische check vóór SubVice", thread-id 1a241340f2ae04d7. Stond op 4 december 2026 als ongelezen in de inbox.
- **Bijlagen en links:** geen bijlagen in de mail zelf. Twee links naar Google Drive (de inhoud is niet opgehaald):
  - Neryx-Roadmap-intern.pdf: https://drive.google.com/file/d/1Re2jtiOu3emDHJ236j4cG1Hps4lc7CCC/view
  - Neryx-Roadmap-WBSO.pdf: https://drive.google.com/file/d/1byAPRZ42q62pTC3PL13WwrkhIdUsXHtC/view
  - Genoemd: de neryx-repo, commit c4df0cb; de dzt-roadmap, branch productroadmap-dennie (05-productroadmap.md en wbso/kandidaten.md).
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026

## De mail (letterlijk)

### Bericht 1: Dennie Zaad aan Losseny, 4 december 2026, 14:17

> Hoi Losseny,
>
> Sinds onze versie van 2 december is er het een en ander bijgekomen. Ik heb
> de roadmap daarom definitief gemaakt, in twee versies:
>
>    - *Intern (alleen DZT):* Neryx-Roadmap-intern.pdf
>    <https://drive.google.com/file/d/1Re2jtiOu3emDHJ236j4cG1Hps4lc7CCC/view>.
>    Hierin plannen we alles wat eerst over drie jaar verdeeld was in 2027. In
>    2028 en 2029 staan nieuwe functies, als voorstel.
>    - *Voor SubVice (WBSO):* Neryx-Roadmap-WBSO.pdf
>    <https://drive.google.com/file/d/1byAPRZ42q62pTC3PL13WwrkhIdUsXHtC/view>.
>    Hierin staan de vraagstukken T1 t/m T8, in de vorm die RVO verwacht.
>
> Nieuw ten opzichte van 2 december:
>
>    - T7: op afstand vaststellen of een apparaat defect is of te herstellen,
>    met een check vóór vertrek en een melding aan de monteur. Dit is voor
>    integrators, zodat ze minder naar storingen hoeven te rijden.
>    - T8: privacyzones die het VMS zelf afdwingt (PGZ).
>    - Security en certificering hebben nu een eigen spoor.
>
> Wil jij beide technisch nalopen? Wat ik van je wil weten:
>
>    1. Klopt het technisch, en wat moet eruit?
>    2. Mis je een vraagstuk, of is er een knelpunt dat concreter kan, op het
>    niveau van API, gedrag of test?
>    3. Kun je deze vragen beantwoorden? Paden zijn in de neryx-repo, commit
>    c4df0cb.
>       - Runbook-motor: runbook_engine_enabled staat standaard uit. Negen
>       playbooks hebben geen enabled: false (pb-01, 02, 04, 10, 11, 14, 20,
>       21 en 26). Worden die meteen actief als de motor aan gaat?
>       - Camera herstarten kan alleen via vapix_restart (Axis). Komt er
>       ONVIF of een andere route voor andere merken? Wat doet
>       vms_camera_cycle precies?
>       - Op welke switches is set_poe getest? Werkt het op de A10 en op
>       Hirschmann?
>       - Klopt het dat er nog geen listener op de Event Server is? Nu wordt
>       er elke 120 seconden gepeild.
>       - check_camera_time_offset wordt alleen in tests aangeroepen. Draait
>       in productie vapix_time_check?
>       - Wat voegen DZT-12 (certificaten) en DZT-17 (RAID) toe aan certs.py
>       en raid.py?
>       - Hoe groot is de stap van single-tenant naar multi-tenant met org_id?
>       En kunnen integrators dezelfde TOTP-login gebruiken als de operator-app?
>       - DZT-21, sabotage: is EventType uit de peiling genoeg, of is T1
>       nodig?
>       - Wat is de stand van de draft-PR's van de Server Guardian en van de
>       test op Windows als SYSTEM? Moet de koppeling van de Client Guardian
>       opnieuw voor de Python-neryx?
>       - PGZ-spike (DZT-47): loopt het masker via de Configuration API of
>       via de MIP SDK, en wie maakt het serviceaccount?
>       - T3: waar komen de tijdstempels van de frames vandaan? T4: waar
>       staat het haalbaarheidsrapport? T5: krijgt de buffer aan boord
> een limiet?
>
> De WBSO-deadline is 20 december. Graag je reactie uiterlijk woensdag 9
> december, dan gaat het daarna naar Thomas.
>
> Zet je opmerkingen gerust in de PDF of als lijstje in je antwoord.
>
> With kind regards,
>
> [handtekening weggelaten]

### Geciteerd in bericht 1: de mail van Dennie Zaad van 2 december 2026, 13:12

Dit is de mail uit thread 1a236abcaeaf99ed ("Vanavond: Technology Roadmap Neryx en WBSO"). Dezelfde tekst staat al letterlijk in /Users/losseny/Projects/roadmap/bronnen/2026-12-02-mail-subvice-agenda.md (bron B22). Omdat dat geen bestand in deze map is, staat het citaat hier voluit.

> On Wed, Dec 02, 2026 01:12 PM, Dennie Zaad <dennie@dztechnologies.nl> wrote:
>
> > Hoi Losseny,
> >
> > Thomas van SubVice vroeg om de Technology Roadmap en om jouw input over
> > programmeertechnische knelpunten. In de bijlage een eerste versie. Vanavond
> > bij het eten wil ik het samen rond maken, zodat we één compleet document
> > naar SubVice kunnen sturen. Lees het vooraf even door.
> >
> > Agenda vanavond:
> >
> > 1. De zes technische vraagstukken (T1 t/m T6), jouw inbreng
> > - Kloppen ze technisch? Wat moet eruit?
> > - Waar verwacht jij echt vast te lopen bij het coderen en testen? Zo
> > concreet mogelijk: welke API, welk gedrag, welke test.
> > - Mis je een vraagstuk?
> >
> > 2. WBSO-basis
> > - Wie doet het werk in 2027 en hoeveel uur per persoon? Alleen medewerkers
> > in dienst tellen.
> > - Welke vraagstukken los jij zelf op in 2027?
> > - Zijn we starter, en hebben we eerder WBSO aangevraagd? (vraag ik zo
> > nodig aan de boekhouder)
> > - Deadline: 20 december.
> >
> > 3. Productkeuzes die het document scherper maken
> > - Camera swap: een reservecamera laten overnemen, of twee camera's als één
> > (zoals het maritieme project)?
> > - Management swap: wat doen we meer dan de failover van Milestone zelf?
> > - Neryx-box: failover recording server van Milestone, of zelf opnemen?
> > Welke licenties?
> > - Wat mag de box zonder mens herstarten: camera, PoE-poort, hele switch?
> > - Bevroren camera: welke herstartopdracht per merk, en waar staan de
> > camera-wachtwoorden?
> > - Tijd aan boord zonder internet: GPS of de tijd van het schip?
> > - Certificaten: een eigen CA op de box?
> >
> > 4. De tijdlijn 2027 tot en met 2029: akkoord?
> >
> > 5. Kort: het lek in de Client Guardian, de sleutels van Amine en de
> > back-up. Wie doet wat, en wanneer?
> >
> > 6. Afspraak: wie past het document aan, en wanneer gaat het naar Thomas.
> >
> > Bewust niet in het document voor SubVice: het lek in de Client Guardian,
> > de sleutels van Amine, firstmate-v3, klantnamen en onze eigen
> > WBSO-inschattingen.
> >
> > De bronnen staan in de dzt-roadmap, branch productroadmap-dennie
> > (05-productroadmap.md en wbso/kandidaten.md).
> >
> > Tot vanavond,
> >
> > With kind regards,
> >
> > [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- Losseny is de geadresseerde (Aan); er is geen cc. Het is een taak direct aan Losseny.
- Dennie vraagt Losseny om beide PDF's (intern en WBSO) technisch na te lopen en drie dingen terug te geven: (1) klopt het technisch en wat moet eruit, (2) ontbreekt er een vraagstuk of kan een knelpunt concreter (API, gedrag, test), (3) antwoorden op elf groepen technische vragen over de neryx-repo op commit c4df0cb.
- Deadline voor de reactie: "Graag je reactie uiterlijk woensdag 9 december, dan gaat het daarna naar Thomas." De WBSO-deadline zelf: "De WBSO-deadline is 20 december."
- Vorm van het antwoord: opmerkingen in de PDF of als lijstje in een antwoordmail.
- Genoemde nummers: DZT-12 (certificaten), DZT-17 (RAID), DZT-21 (sabotage), DZT-47 (PGZ-spike); vraagstukken T1 tot en met T8; playbooks pb-01, 02, 04, 10, 11, 14, 20, 21 en 26. Bij geen van deze nummers staat in de mail wie het oppakt.
- De inhoud van de twee PDF's is niet opgehaald.
