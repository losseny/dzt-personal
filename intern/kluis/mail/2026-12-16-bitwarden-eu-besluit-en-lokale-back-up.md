# Bitwarden EU: besluit van Dennie, en antwoord van Losseny over de lokale back-up (16 december 2026)

- **Wat het is:** Dennie kiest Bitwarden EU en vraagt of een lokale back-up kan; Losseny antwoordt
- **Van / aan / cc:** 1) van Dennie aan Jona, cc Losseny; 2) van Losseny aan Dennie, cc Jona
- **Datum en tijd:** woensdag 16 december 2026: 1) 11:15 (10:15 UTC); 2) verstuurd in de middag, na 13:33
- **Waar het origineel staat:** Gmail, onderwerp "Re: Concept voorstel Bitwarden", thread-id `1a27e21fbe6f9286`; berichten
  `1a27e59ab84b4b01` en `1a27ed8427e06a54`
- **Bijlagen:** bij deze twee berichten geen nieuwe. Het rapport van Jona ("Onderzoek wachtwoordbeheer DZT v2.0.pdf") zit bij
  het eerste bericht in de draad (16 december 2026, 10:14)
- **Opgesteld en verstuurd door:** Claude, op verzoek van Losseny (*"verstuur hem"*, 16 december 2026)
- **Waarom het hier staat:** het besluit over de kluis bepaalt ook waar het token en de herstelsleutel van de
  Neryx-back-up heen gaan ([../../../development/neryx/taken.md](../../../development/neryx/taken.md), taak 8)

## De mail (letterlijk)

### 1. Dennie, 11:15

> Ok.
> Lets do bitwarden eu.
> Met lokale backup (kon dat?)

### 2. Losseny

> Hoi Dennie,
>
> Ja, dat kan. Een beheerder kan de hele gedeelde kluis exporteren naar een bestand met een eigen wachtwoord erop. Dat bestand bewaren we dan zelf. Met dat wachtwoord is het ook in een ander Bitwarden-account terug te zetten, dus we zitten niet vast aan dit account. Het wachtwoord moet dan wel ergens buiten Bitwarden liggen.
>
> Het gaat niet vanzelf. Een ingebouwde automatische export heb ik bij Bitwarden niet gevonden, maar het kan wel met een script. Secrets Manager heeft een eigen export. Daarvan staat er niet bij dat die versleuteld is, dus dat moeten we dan zelf doen. Of bijlagen meekomen in de export van de gedeelde kluis, moeten we nog testen.
>
> Ik neem dit mee in het plan van aanpak. Waar wil je de lokale back-up hebben staan?
>
> Groet,
> Losseny

## Onderbouwing (Gevonden, Claude, 16 december 2026; uit de documentatie, niet getest)

- Export van de gedeelde kluis door beheerders: https://bitwarden.com/help/export-shared-vaults/
- Export met wachtwoord, terug te zetten in elk account: https://bitwarden.com/help/encrypted-export/
- Script met de CLI (`bw export --organizationid`): https://bitwarden.com/help/cli/
- Export van Secrets Manager: https://bitwarden.com/help/export-secrets-data/

## Acties

- [ ] Losseny: de lokale back-up meenemen in het plan van aanpak (gezegd door Losseny, 16 december 2026: *"ik neem het mee
      in de plan van aanpak hoeft jona opzich niet te doen"*). Jona schreef op 16 december 2026 het plan van aanpak te maken;
      afstemmen wie wat doet: open.
- [ ] Dennie: waar de lokale back-up moet staan. Open.
- [ ] Testen of bijlagen meekomen in de export van de gedeelde kluis.
