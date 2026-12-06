# Neryx: proef op kantoor met de box als enige weg naar de recorder (29 november 2026)

- **Wat het is:** mail van Dennie Zaad aan Losseny met een voorstel voor een proef op kantoor: de Neryx-box als enige verbinding naar een recorder zonder internet. Dennie vraagt om de mening van Losseny.
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Losseny Diaby (losseny@dztechnologies.nl); cc Jona van der Kroon (jona@dztechnologies.nl).
- **Datum en tijd:** zondag 29 november 2026, 18:06 Nederlandse tijd (API: 2026-11-29T17:06:34Z). Dat is vóór de indiensttreding van Losseny op 1 december 2026.
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Neryx: proef op kantoor met de box als enige weg naar de recorder", thread-id 1a228460b7b5b5e6.
- **Bijlagen en links:** de mail zegt: "Het hele ontwerp en het onderzoek erachter stuur ik als twee bestanden mee." De API geeft bij dit bericht echter geen bijlagen. Of de twee bestanden ontbreken of apart zijn gestuurd, is [onbekend]. Geen links. Genoemd: install-agent.ps1 -RecorderSsh.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026

## De mail (letterlijk)

> Hoi Losseny,
>
> Ik wil onderzoeken of we de Neryx-box kunnen inzetten als veilige
> tussenstap naar het securitysysteem van de klant. De recorder krijgt dan
> zelf geen internet. De box staat ernaast, achter de firewall van de klant,
> en is de enige weg: voor de bewaking, voor ons beheer en voor updates.
>
> De helft staat al in de code: de agent naast de recorder (recorder_ssh),
> alleen uitgaand verkeer, goedkeuring per wijziging, het toegangsvenster en
> de ondertekende agent. Wat ontbreekt zijn updates via de box, beheer zonder
> Headscale op de recorder zelf, en verplicht ondertekende scriptbundels.
>
> Ik heb een ontwerp laten uitschrijven voor een proef op kantoor. Het is een
> voorstel, geen opdracht. Ik hoor graag wat jij ervan vindt voordat we iets
> plannen, ook ten opzichte van v1.0.
>
> *De opstelling*
>
>    - Een testrecorder met XProtect, zonder standaardgateway en zonder DNS
>    naar buiten.
>    - Een box (Windows-pc met twee netwerkpoorten) met de agent erop.
>    Doorsturen en NAT staan uit.
>    - Een of twee camera's. Alles in een eigen netwerk, met een eigen
>    proefsite in Neryx. Geen klantsysteem.
>
> *De stappen*
>
>    1. Nulmeting met internet, met install-agent.ps1 -RecorderSsh.
>    2. De gateway eraf en een week laten staan. Per dag meten wat breekt:
>    tijd, licentie, Defender, Windows Update, certificaatcontrole.
>    3. Beheer via de box: RDP zonder Headscale op de recorder. Geen
>    subnetrouter.
>    4. Windows-updates via een filter op de box dat alleen de adressen van
>    Microsoft doorlaat.
>    5. Defender-definities via een share op de box.
>    6. De box uit: neemt de recorder door op, en hoe meldt Neryx het?
>
> *Wat ik aan het eind wil weten*
>
>    - Per controle: werkt, werkt met aanpassing, of werkt niet.
>    - Welke adressen de recorder nog probeert te bereiken.
>    - Welke gaten de agent in deze modus heeft. Ik verwacht de shell naar de
>    recorder en de live-stream.
>    - Een raming van het werk om die gaten te dichten.
>
> De raming voor de proef zelf is ongeveer drie werkdagen, verspreid over
> twee weken. Dat is een raming, geen toezegging.
>
> Het hele ontwerp en het onderzoek erachter stuur ik als twee bestanden mee.
> Twee dingen daarin zijn niet nagelezen: de lijst met Microsoft-adressen
> voor het filter, en of Squid op Windows goed genoeg werkt. Die horen bij de
> proef.
>
> Wil je het doorlezen en laten weten wat je mist of anders zou doen?
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- Losseny is de geadresseerde (Aan); Jona staat in de cc. Het is een vraag om mening of reactie aan Losseny, geen opdracht om de proef uit te voeren: "Het is een voorstel, geen opdracht. Ik hoor graag wat jij ervan vindt voordat we iets plannen, ook ten opzichte van v1.0."
- Concreet: "Wil je het doorlezen en laten weten wat je mist of anders zou doen?"
- Deadline: er staat geen datum in de mail. De proef zelf is geraamd op "ongeveer drie werkdagen, verspreid over twee weken"; dat is volgens de mail een raming, geen toezegging, en er is niets gepland.
- Geen ticket-, issue- of projectnummers. Wie de proef zou uitvoeren, staat niet in de mail.
