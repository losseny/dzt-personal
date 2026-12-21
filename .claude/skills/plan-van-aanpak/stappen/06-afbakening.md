# Stap 6: de afbakening per module

Stap van de skill [plan-van-aanpak](../SKILL.md). Vorige: [05-overgang.md](05-overgang.md). Volgende: [07-techniek-en-opbouw.md](07-techniek-en-opbouw.md).

**Wat je doet:** per module van de ontleding vastleggen of hij meegaat en hoe. **Wat je bereikt:** "alles wat de oude versie kan"
wordt concreet, in tientallen keuzes in plaats van duizenden.

## De velden per module

| Veld | Keuzes |
|---|---|
| Gaat mee? | ja, zoals het is / ja, maar anders / samenvoegen (geen eigen module meer) / deels / niet |
| Waar? | het deel van de nieuwe versie waar hij komt (bij het portaal: algemeen, Mijn DZT, ontwikkeling of de kern eronder) |
| Kernmodule? | ja of nee. Kernmodules zitten in de nieuwe versie voordat de oude wordt overgenomen |
| Waarom | de reden, met de bron |

## Zo doe je het

1. **Haal de cijfers per module uit de ontleding:** het aantal functionaliteiten (uit de index), de stand (aan, achter een flag,
   schaduw, doorgestuurd) en het aantal knelpunten. Tel met een script.
2. **Vul zelf in,** op grond van de ontleding, de eisen en de besluiten. Lees de code niet opnieuw.
3. **Zet de twijfelgevallen apart** als vragen, met wat Claude zou doen.
4. **Schrijf het uit** in `afbakening/afbakening.md` (de velden, de uitkomst in aantallen, de kernmodules, de vragen) en per domein een
   bestand met een rij per module.
5. **Neem het door.** Verwerk het antwoord: de status van voorstel naar besloten, de twijfelgevallen ingevuld, de telling opnieuw.

## Wat je eerlijk zegt

- Binnen een module kan een deel wel en een deel niet meegaan; dat wordt per feature bepaald.
- Wat achter een flag staat neem je mee, omdat niet bekend is of het in productie aan staat.
- De cijfers zijn van het meetpunt.

## Waar het bij het portaal misging

Claude stelde voor om wat voor één persoon was gebouwd (privé-onderdelen en losse hulpmiddelen van de eigenaar) niet mee te nemen.
Losseny: *"Nee deze moeten mee. Waarom zouden ze niet mee moeten gaan??"*. De les: de eis "alles wat de oude versie kan" gaat voor.
Stel alleen voor iets weg te laten als er een besluit is dat het vervalt (een dienst die wordt opgezegd, een eenmalige import). Wat
een eigen afscherming vraagt gaat mee en krijgt die afscherming.

Uitkomst bij het portaal: van de 55 modules gaan er 28 mee zoals ze zijn, 21 anders, 3 worden samengevoegd, 1 deels en 2 niet; 15
kernmodules.

## Klaar als

Losseny de afbakening heeft doorgenomen en elk domeinbestand de status "besloten" heeft.
