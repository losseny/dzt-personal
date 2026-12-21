# CAR-17 De onboardingmails van Neryx

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de vaste inhoud van twee mails van de Care-reis: welkom op de startdag en achter de schermen zeven dagen later, in het Nederlands (je-vorm) of het Engels, als platte tekst en als HTML in de huisstijl met een plek voor de handtekening.
- **Stand in v1:** aan als tekst; verstuurd wordt er niets (CAR-12). `[gecontroleerd]`.
- **Wie:** geen recht; puur, zonder I/O en zonder AI (`care/onboardingmail.mjs:2`).
- **Schermen:** geen; de mail staat als voorstel in Command (CAR-12).
- **Routes, functie of taak:** `onboardingMail` (`care/onboardingmail.mjs:138-141`), aangeroepen uit `mailTekst` (`care/reis.mjs:73-74`); `HANDTEKENING_PLEK` wordt gebruikt in `gmail.mjs:19` en `gmail.mjs:102`.
- **Regels:** Engels als de aanspreekvorm `en` is, of zonder vorm bij een Engelstalige klant; anders Nederlands (`care/onboardingmail.mjs:49`). Velden alleen uit contract en klant: voornaam van het contact, voornaam van de techneut, klantnaam, taal en rapport per maand of kwartaal (`care/onboardingmail.mjs:5`, `care/onboardingmail.mjs:52-54`). Het onderwerp begint met de klantnaam (`care/onboardingmail.mjs:56`, `care/onboardingmail.mjs:78`). Tekst wordt ge-escaped; `**...**` wordt vet (`care/onboardingmail.mjs:15-16`). Namen van medewerkers, een e-mailadres en een webadres staan hard in de tekst (`care/onboardingmail.mjs:11-12`, `care/onboardingmail.mjs:41-42`, `care/onboardingmail.mjs:71-72`, `care/onboardingmail.mjs:93-94`; namen niet overgenomen). Het logo komt van een vast adres op `mijn.dztechnologies.dev` (`care/onboardingmail.mjs:10`).
- **Gegevens:** geen.
- **Toets:** `care/toets.mjs:28` (welkom op de startdag, achter de schermen zeven dagen later, beide met HTML), `care/toets.mjs:186`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `onboardingMail`, `blokken`, `html`, `tekst`, `taalVan`, `SUPPORT` | `care/onboardingmail.mjs:138`, `care/onboardingmail.mjs:51`, `care/onboardingmail.mjs:26`, `care/onboardingmail.mjs:45`, `care/onboardingmail.mjs:49`, `care/onboardingmail.mjs:12` |
