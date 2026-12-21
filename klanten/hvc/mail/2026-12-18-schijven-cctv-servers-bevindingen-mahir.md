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
