# CMD-16 Instellingen met tabbladen

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm Instellingen met tabbladen; elk tabblad is een bestaand scherm dat zijn eigen inhoud tekent, waarna de titel
  "Instellingen" en de rij tabbladen erboven komen.
- **Stand in v1:** aan.
- **Wie:** per tabblad (`app.js:3126-3135`): Persoonlijk iedereen; Accounts en bedrijf met `beheer.accounts`, `beheer.stamdata` of
  `beheer.bedrijf`; Tarieven met `tarief.lezen`; Producten met `product.lezen`; Koppelingen met `koppeling.beheer`; Schakelaars en
  AI en automatisering alleen de eigenaar; Linear-triage alleen de eigenaar en alleen zolang `st.ik.schrijver` niet `portaal` is.
- **Schermen:** `#instellingen/<tab>` (`toonInstellingen`, `app.js:3137-3148`).
- **Routes, functie of taak:** geen eigen route. Per tabblad: `persoonlijkTab` ([CMD-17](cmd-17-persoonlijk-weergave-onderweg-en-agenda.md)),
  `toonBeheer` (module identiteit en klanten), `tarievenTab` (module uren en ritten-en-reiskosten, `app.js:3172-3176`), `toonProducten`
  (module offertes), `koppelingenTab` (module geheimen-en-koppelingen, `app.js:3177-3180`), `schakelaarsTab`
  ([CMD-18](cmd-18-schakelaars-lezen.md)), `achtergrondTab` (module achtergrond-en-ai, `app.js:3193`), `toonTriage` (module service).
- **Regels:**
  - Een onbekend tabblad valt op het eerste dat mag (`app.js:3139`).
  - De kop van het tabblad gaat bovenaan, een eventuele rij mailtabs eruit (`app.js:3142-3145`).
  - Oude adressen gaan hierheen ([CMD-04](../opbouw-en-navigatie/cmd-04-navigeren-op-het-adres.md), `app.js:386-388`).
- **Gegevens:** geen eigen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor het raamwerk; de inhoud van de tabbladen hoort bij de genoemde modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isEigenaar`, `INSTELLINGEN` | `app.js:3124-3136` |
| `toonInstellingen` | `app.js:3137-3148` |
