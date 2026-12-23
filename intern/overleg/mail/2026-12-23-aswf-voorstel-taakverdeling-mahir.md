# Mail: ASWF, voorstel taakverdeling (Mahir, 23 december 2026)

- **Wat het is:** Mahir stelt voor hoe twee stukken voor Dennie (klaar vóór 5 januari 2027) worden verdeeld: Mahir de redundantie zonder dubbele
  opslag, Losseny en Jona een korte scope voor de GigE Vision-encoder
- **Van / aan:** Mahir Ezmar aan Losseny en Jona; woensdag 23 december 2026, 17:08 (16:08 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "ASWF: voorstel taakverdeling, graag akkoord", thread-id `1a2a3a9b1ece5236`
- **Let op:** in de overdracht van Dennie (19 december 2026, punt 15) heten deze twee stukken **RH Marine**, niet ASWF. [onbekend] welke klant het is.
- **Vastgelegd door:** Claude, 23 december 2026. **Weggelaten:** de handtekening; de Google-omleiding om de twee links naar het portaal

## De mail (letterlijk)

Hoi Losseny\Jona,

Dennie heeft ons gevraagd om voor ASWF twee stukken uit te werken. Hij
kijkt er op 5 januari naar. Ik stel voor dat we ze zo verdelen:

*Ik: redundantie zonder dubbele opslag*
De videobron stuurt dezelfde stream twee keer, via twee gescheiden
netwerken. Valt het ene netwerk weg, dan is de andere stream er nog. Ik
zoek uit hoe we dat in Milestone opnemen met zo min mogelijk beeldverlies
en zonder alles dubbel op te slaan. Ik vergelijk drie opties:

   1. *Samenvoegen (SMPTE 2022-7):* een ontvanger maakt van beide streams
   één stream. Mist er een pakket in de ene, dan komt het uit de andere. Dit
   werkt alleen als beide streams precies dezelfde RTP-pakketten sturen.
   2. *Omschakelen (TSDuck of GStreamer):* software gebruikt één stream en
   schakelt over als die wegvalt. Dat geeft een kort gat in het beeld.
   3. *Beide opnemen:* Milestone neemt beide streams op en bewaart de
   tweede korter. Ik kijk ook of Milestone de tweede alleen kan opnemen als de
   eerste wegvalt.

Per optie zoek ik uit hoe groot het gat in het beeld is, hoeveel opslag en
licenties het kost, wat er extra nodig is en wat de risico's zijn. Ik begin
met meten of beide streams echt gelijk zijn, want daar hangt de keuze van
af. Het resultaat is een advies van 1 tot 2 pagina's, met een
vergelijkingstabel, een aanbeveling en wat er nog getest moet worden.

*Losseny\Jona: een korte scope voor de GigE Vision-encoder (ongeveer 1
pagina)*
De route is: beeld ophalen met de SDK, omzetten naar H.264 en aanbieden aan
Milestone, eerst in het lab. Het is alleen een plan, je hoeft nog niets te
bouwen. In de scope komen:

   1. het doel
   2. de stappen
   3. wat onze eerdere test heeft opgeleverd en wat nog ontbreekt
   4. benodigde hardware, software en licenties
   5. wat er getest wordt en wanneer het goed genoeg is
   6. een schatting van de uren per stap
   7. wat er niet bij hoort, en de risico's

Er hoeven geen prijzen in.

*Wat er al is*
Jona en ik hebben de encoder al getest, dus je begint niet vanaf nul:

   - 4 december: beeld in Milestone met de SDK, een eigen Python-script en
   ffmpeg.
   - 11 december: beeld in Milestone met GStreamer en Aravis, zonder SDK en
   zonder eigen code.
   - Nog niet gedaan: een duurtest, de vertraging precies meten en meer
   streams tegelijk.

Alles staat in het portaal (inloggen nodig):

   - Rapport v0.3 <https://portal.dztechnologies.dev/api/stijldocumenten/24/pdf>:
   conclusies en metingen
   - Logboek v1.2 <https://portal.dztechnologies.dev/api/stijldocumenten/27/pdf>:
   alle stappen en foutmeldingen

Kun je een link niet openen, laat het me weten.

Wanneer kunnen we er kort samen naar kijken? Ik wil dan ook bespreken of we
van de SDK uitgaan of van de route van 11 december.

Beide stukken moeten vóór 5 januari klaar zijn. Ze zijn intern, dus stuur
ze nog niet door naar de klant.
