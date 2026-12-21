# URN-19 Project- en taakvoorstel bij een titel

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een afspraak, een ticket of een losse titel stelt het systeem een project en een taak voor, met `zeker` (waar of niet waar) en een tot drie kandidaten. Een regel, geen model.
- **Stand in v1:** aan; geen flag in `projectVoorstellen` of `projectUitTitel` (`uren.mjs:217-404`). Geen eigen scherm. `[gecontroleerd]`.
- **Wie:** geen eigen recht; werkt op de eigen uren van de gebruiker.
- **Schermen:** geen scherm; onderdeel van URN-18, URN-20, URN-21, URN-22 en URN-25. `projectUitTitel` wordt ook door Notities en Wispr gebruikt.
- **Routes, functie of taak:** geen eigen route. Functies: `projectVoorstellen` (`uren.mjs:231-404`), `projectUitTitel` (`uren.mjs:217-227`), `patroon` (`uren.mjs:180-184`), `kaleTitel` (`uren.mjs:211`).
- **Regels:** bronnen zijn de eigen uren met een notitie van de laatste 180 dagen, hooguit 3000 (`uren.mjs:236-238`), het gebruik per project en taak (`uren.mjs:240-244`), de actieve klanten (`uren.mjs:245`) en de namen van het team (`uren.mjs:246-249`). De volgorde: een vaste regel voor de training en de reistijd van één met name genoemde klant (`uren.mjs:295-302`, namen niet overgenomen); dezelfde titel eerder geboekt, zeker alleen bij precies dezelfde titel en steeds hetzelfde project (`uren.mjs:303-310`); een geleerd patroon uit wat hij zelf koos, zeker vanaf twee keer (`uren.mjs:258-268`, `uren.mjs:311-316`); een trefwoord in de titel dat een taaknaam geeft (`uren.mjs:163-170`, `uren.mjs:317-320`); het eigen project met een vaste naam (`uren.mjs:321-326`); de klant via de deelnemers of via de klantnaam in de titel (`uren.mjs:327-334`); een klant zonder project wordt de taak sales op het eigen bedrijf (`uren.mjs:335-343`); kernwoorden van een projectnaam in de titel (`uren.mjs:344-356`); de projecten van de klant (`uren.mjs:357-362`); een kenmerkend woord dat in precies één projectnaam staat (`uren.mjs:363-370`); een interne taak op het eigen bedrijf (`uren.mjs:371-375`); een afkorting in hoofdletters die in precies één projectnaam staat (`uren.mjs:376-382`); de laatste keuze op een wisselend patroon (`uren.mjs:383-384`). Reistijd krijgt alleen de taak `travel hours`, op het project van de afspraak ernaast binnen een uur of anders op het eigen bedrijf (`uren.mjs:285-288`, `uren.mjs:387-403`, `uren.mjs:229`). Nooit zeker: reistijd, een onzekere afspraak en een afspraak waar volgens de tekst anderen uit het team staan (`uren.mjs:250-257`, `uren.mjs:390`). Het eigen bedrijf wordt herkend aan de klantnaam (`uren.mjs:230`, `uren.mjs:274`).
- **Gegevens:** leest `uur`, `project`, `project_taak`, `taak`, `klant`, `gebruiker`.
- **Toets:** `toets.mjs:1117`, `toets.mjs:942`.
- **Zekerheid:** `[gecontroleerd]`; `klantVan` uit `dag/voorbereiding.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectVoorstellen`, `projectUitTitel`, `patroon`, `kaleTitel`, `TREFWOORD` | `uren.mjs:231`, `uren.mjs:217`, `uren.mjs:180`, `uren.mjs:211`, `uren.mjs:163` |
