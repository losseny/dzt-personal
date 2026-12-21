# Stap 3: de knelpunten van de oude versie op een rij

Stap van de skill [plan-van-aanpak](../SKILL.md). Vorige: [02-doel-en-eisen.md](02-doel-en-eisen.md). Volgende: [04-uitgangspunten.md](04-uitgangspunten.md).

**Wat je doet:** alle knelpunten uit de ontleding bundelen en in thema's indelen. **Wat je bereikt:** je weet wat er in de oude
versie het vaakst misgaat, als onderbouwing voor de keuzes in de volgende stappen.

## Waarom

Losseny kon bij het portaal niet zeggen wat het slechtst werkt: *"niet specifiek iets kan je dat niet uot de analyse halen??"*. De
ontleding heeft per module een `knelpunten.md`; samen zijn dat er veel (bij het portaal 997).

## Zo doe je het

1. **Bundelen met een script.** Zet `scripts/knelpunten.py` uit de skill in de map `scripts/` van de ontleding en draai het. Het
   schrijft `roadmap/knelpunten-v1/knelpunten-v1.md` (de telling per module) en per domein een bestand met de titels en een link. De
   tekst en de vindplaatsen blijven in het bestand van de module.
2. **In thema's indelen.** Laat een schrijver (een agent) alle titels lezen en ze in thema's zetten, op de titel en bij twijfel op de
   beschrijving. Uitkomst: `themas.md` (per thema het aantal knelpunten, het aantal modules, voorbeelden en een beschrijving) en
   `indeling-per-thema.md` (per thema de knelpunten zelf, zodat de aantallen na te lopen zijn).
3. **Geen oplossingen.** Een thema is een waarneming. Wat de nieuwe versie anders moet doen komt later, per feature.

Bij het portaal: 24 thema's. De grootste: dezelfde regel op meer plekken (80), rechten, toegang en privacy (73), grote verweven
bestanden (72) en vaste namen en waarden in de code (70).

## Waar je het voor gebruikt

- Bij een advies: een keuze onderbouwen met het thema en het aantal (bijvoorbeeld drie portalen op één kern, omdat "twee wegen voor
  hetzelfde" in de oude versie 60 knelpunten telt).
- Bij de opbouw: de paar regels die in de code template moeten ([07-techniek-en-opbouw.md](07-techniek-en-opbouw.md)).
- Bij de features: elke feature noemt de knelpunten die hij raakt.

## Klaar als

De telling, de thema's en de indeling per thema in `roadmap/knelpunten-v1/` staan en `roadmap.md` ernaar verwijst.
