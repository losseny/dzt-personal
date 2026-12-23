# Mail: schijven CCTV-servers, bevindingen en vervolgstap (18 december 2026)

- **Wat het is:** mail van Mahir aan Arne Kooijman (HVC): MSSVR2 is in orde; op MSSVR1 werkt de schijf in slot 9 niet meer sinds 2 juli 2026; met een voorstel in drie stappen om de schijf te testen, op te sturen voor de garantie en het slot te testen
- **Van / aan / cc:** van Mahir Ezmar (mahir@dztechnologies.nl); aan Arne Kooijman (HVC, a.kooijman@hvcgroep.nl); cc Dennie, Jona en Losseny
- **Datum en tijd:** vrijdag 18 december 2026, 11:08 (10:08 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Schijven CCTV-servers – bevindingen en vervolgstap", thread-id `1a288a0050a2cc7c`
- **Bijlagen:** geen
- **Verwant:** [kijkpost weegbrug, bevindingen van Mahir en logbestanden van Arne](2026-12-16-kijkpost-weegbrug-bevindingen-mahir.md); [de samenvatting van de stand-up van 18 december 2026](../../../intern/overleg/mail/2026-12-18-samenvatting-stand-up-jona.md); [de overdracht van Dennie, punt 4](../../../intern/overleg/mail/2026-12-19-overdracht-21-december-tot-4-januari-dennie.md)
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Mahir

## De mail (letterlijk)

Hoi Arne,

Bedankt voor de foto's en het neerzetten van de tool op de servers. Daarmee
heb ik de schijven gisteren kunnen uitlezen.

Wat ik zag:
- MSSVR2 (de server waar alle opnames op staan) is in orde. Alle 10
schijven werken.
- Op MSSVR1 werkt 1 van de 10 schijven niet meer, die in slot 9. Dat is al
zo sinds 2 juli, de dag dat de schijven vervangen zijn. Windows liet dit
niet zien, daarom is het niet eerder opgevallen. De RAID werkt nog, maar
heeft nu geen reserve meer.
- De andere 9 schijven in MSSVR1 zijn gezond, zonder fouten of
waarschuwingen.

De schijf in slot 9 valt onder garantie. Ons voorstel in volgorde:
1. Zet de schijf uit slot 9 in een leeg slot van MSSVR1. Dan kijken wij op
afstand of de server hem daar wel ziet. Zo weten we of het aan de schijf
ligt of aan slot 9.
2. Haal de schijf uit slot 9 van MSSVR1 en stuur hem naar ons op, dan
regelen wij de garantie.
3. Hebben jullie toevallig een reserveschijf liggen (SATA, minimaal 16 TB)?
Dan kun je die in slot 9 zetten, zodat wij kunnen testen of het slot zelf
goed werkt. Hebben jullie er geen, dan laat je slot 9 leeg. Zodra we de
schijf via de garantie terugkrijgen, kan die in slot 9 en kijken we of het
daarmee werkt.

Een paar belangrijke punten:
- Controleer goed dat het echt slot 9 is. De slotnummers staan onderaan de
server. Haal geen andere schijf uit MSSVR1, want dan valt de hele RAID weg.
- Alleen de schijf wisselen, verder niets instellen. Laat het ons weten als
het gedaan is, dan kijken wij of de server de schijf ziet en regelen wij de
rest.

Laat maar weten wanneer het uitkomt, of als je vragen hebt.

## Vervolg: Arne en Mahir, 22 en 23 december 2026

- **Gmail:** onderwerp "Re: Schijven CCTV-servers – bevindingen en vervolgstap", thread-id `1a288a0050a2cc7c`
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekening van Arne (met logo, telefoonnummer, adres, links en disclaimer van HVC) en de citaten van eerdere berichten (staan hierboven). De verwijzingen naar ingesloten afbeeldingen (`[cid:...]`) zijn vervangen door `[afbeelding]`. Mahir heeft in zijn antwoord geen handtekening

### Arne Kooijman, 22 december 2026, 11:32 (10:32 UTC) (aan Mahir, cc Dennie, Jona en Losseny; bericht `1a29d500f3b80b5d`)

- **Bijlagen:** acht afbeeldingen (`image.png`): volgens de tekst drie foto's van de schijven, de rest uit de handtekening. Niet geopend

Hi Mahir,

Is dit schijf 9? Dus moet ik tellen van links naar rechts en doortellen per rij.
[afbeelding]

Of is dit schijf 9? En moet ik tellen van boven naar onder en doortellen per kolom.
[afbeelding]

Volgens mij zijn deze twee leeg? Kun jij dit zien toevallig?
[afbeelding]

Wij hebben geen reserveschijf maar ik denk dat ik deze actie in het nieuwe jaar pas ga doen.
Aangezien dit al even speelt en we geen hinder ondervinden laat ik het even zo tijdens de feestdagen.
Heb geen zin om de boel omver te schoppen de laatste dagen van het jaar ;-)

Bedankt voor je hulp zo ver en fijne feestdagen.

Met vriendelijke groet,

Arne Kooijman

Process Control Engineer

### Mahir, 23 december 2026, 10:40 (09:40 UTC) (aan Arne, cc Dennie, Jona en Losseny; bericht `1a2a245d38bed18b`)

- **Bijlagen:** acht afbeeldingen (`image.png`), meegekomen met het citaat van Arne. Niet geopend

Hoi Arne,

Goed dat je het even navraagt. Ik denk dat het geen van beide is, maar de
bovenste schijf in de rechter kolom. Dat wil ik eerst samen met je
controleren, want als de verkeerde schijf eruit gaat, valt de hele RAID
weg. Laat dat dus nog even zitten.

Na de feestdagen is prima. Ik kan dan op afstand de lampjes van de goede
schijven laten knipperen, terwijl je bij de server staat. Zo zien we meteen
welke eruit moet. Heb je een datum in gedachten? Anders hebben we tegen die
tijd nog wel even contact.

De twee plekken lijken inderdaad leeg.

Fijne feestdagen!
