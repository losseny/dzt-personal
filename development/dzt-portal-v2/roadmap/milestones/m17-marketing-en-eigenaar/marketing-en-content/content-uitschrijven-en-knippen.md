# Feature: Content Hub: uitschrijven, knippen en ondertitels

> **Status:** gepland
> **Milestone:** [m17-marketing-en-eigenaar.md](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [marketing-en-content.md](../../../../v1/modules/marketing/marketing-en-content/marketing-en-content.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening marketing](../../../afbakening/marketing.md); [eisen.md](../../../eisen.md), eis 1 en eis 2

## Wat de gebruiker kan

Een geuploade video wordt uitgeschreven met woordtijden. Het portaal stelt voor wat eruit moet: stiltes, stopwoorden en herpakkers. In de editor past de eigenaar het knippen aan, verbetert hij woorden en zet hij met een klik Engelse ondertitels klaar.

## Vervangt uit v1

- MKT-24 - Uitschrijven met woordtijden
- MKT-25 - Het knipvoorstel
- MKT-26 - De editor: knippen en woorden verbeteren
- MKT-27 - Engelse ondertitels

## Stand in v1

Aan. Uitschrijven en het knipvoorstel lopen in de ronde en vragen een OpenAI-sleutel of het lokale gereedschap; de Engelse ondertitels komen op een klik.

## Wat anders moet dan in v1

- Afbakening: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 3: Vaste waarden in de code.
- knelpunt 8: Dezelfde regels op twee plekken.
- knelpunt 16: Geluid en tekst gaan naar buiten.

## Hangt af van

[content-video-aanleveren.md](content-video-aanleveren.md); [content-verwerking-en-beheer.md](content-verwerking-en-beheer.md) voor de ronde; de Whisper-API van OpenAI of het lokale gereedschap; Claude voor de vertaling.

## Open vragen

Geen
