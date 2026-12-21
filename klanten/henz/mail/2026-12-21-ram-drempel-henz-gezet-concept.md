# Concept: RAM-drempel van Henz gezet (aan Jona en Mahir, cc Dennie)

- **Wat het is:** bericht van Losseny dat HZ-03 is uitgevoerd: de oorzaak, wat er nu staat en wat er nog meer gevonden is
  ([henz.md](../henz.md), §5.5).
- **Aan:** Jona (jona@dztechnologies.nl) en Mahir (mahir@dztechnologies.nl); **cc:** Dennie (dennie@dztechnologies.nl).
- **Reageert op:** de thread "Fwd: [ORANGE] henz — RAM at 76.6%" (thread `1a25cd3ba5647ca0`), als antwoord op het laatste
  bericht van Losseny (`1a26acf38d74cd8f`, 12 december 2026).
- **Waarom aan Mahir:** volgens de overdracht van Dennie (19 december 2026, punt 6) is Mahir eigenaar van de RAM-melding
  van Henz.
- **Gevraagd door Losseny** (21 december 2026): *"maak een concept mail aan jona en mahir met dennie in cc"*.
- **Geschreven met** de skill `schrijf-mail`. **Opgesteld door:** Claude, 21 december 2026.
- **Verstuurd** door Claude op verzoek van Losseny (*"oke verstuur"*), 21 december 2026, versie 3 (bericht
  `1a2996c0f7af2c4a`, thread `1a25cd3ba5647ca0`, aan Jona en Mahir, cc Dennie). Vooraf nagekeken: het concept in Gmail was
  ongewijzigd. Het concept `r8088843100329618904` is daarna verwijderd. Eerdere concepten (`r2633707577445230696`,
  `r2943411490057237823`, `r3484376719489197478`) waren al verwijderd.
- **Opmerkingen van Losseny:**
  - versie 1 (21 december 2026): *"die vraag hoeft niet we weten al wie het heeft gedaan, was waarschijnlijk amine"*.
    Verwerkt in versie 2: de vraag over office-desktop eruit; de vaststelling blijft staan.
  - versie 2 (21 december 2026): *"laten we ook gelijk dan de office-desktop oplossen"*. office-desktop is teruggezet naar
    de standaard; versie 3 zegt dat. (Een tussenversie had "levert dat niet op", een voorspelling; vervangen door wat de
    cijfers van de afgelopen week laten zien.)

---

**Onderwerp:** Re: Fwd: [ORANGE] henz — RAM at 76.6%

Hallo Jona en Mahir,

De RAM-drempel van Henz staat sinds vandaag op 85% oranje en 90% rood, zoals Dennie op 11 december voorstelde. Henz krijgt
nu pas een melding als het geheugen boven de 85% komt. De server draait normaal rond 83%.

Ik heb in de database van Neryx op de productieserver gekeken. De wijziging van november draait wel: de instelling per site
bestaat. Alleen was er bij Henz nooit een waarde ingevuld, dus gold de standaard van 75%. Daardoor kwam de melding van
9 december bij 76,6%. Of de 90/95 van november nooit is gezet of later verloren is gegaan, is niet meer te zien.

Mahir, dit is het punt over de RAM-melding van Henz uit de overdracht van Dennie. De drempel geldt alleen voor de site
henz. Henz AI en Henz Client staan nog op de standaard van 75% oranje en 90% rood.

Bij het nakijken zag ik ook dat de site office-desktop op 101% stond voor RAM, waardoor die nooit een RAM-melding gaf.
Die heb ik teruggezet naar de standaard. In de afgelopen week kwam hij niet boven de 80%; met de standaard was er dus geen
rode melding of ticket gekomen.

Groet,
Losseny
