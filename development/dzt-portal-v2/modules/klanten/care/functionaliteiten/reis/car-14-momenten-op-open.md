# CAR-14 Momenten op Open

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een moment dat klaarstaat en op iemand wacht, verschijnt als rij op Open met een zin over wat er moet gebeuren; ook een akkoord op een Care-offerte zonder contract. De rij verdwijnt als het moment op klaar gaat.
- **Stand in v1:** aan in de module regels-en-ketens; de rijen komen alleen als de ronde (CAR-11) momenten op `open` zet. `[gecontroleerd]`.
- **Wie:** de rij staat op Open (wie Open ziet, hoort bij de module vandaag-en-dag).
- **Schermen:** Open; de link gaat naar de klantkaart (`regels/kern.mjs:80`).
- **Routes, functie of taak:** geen route in deze module; de regel `care_moment` (`regels/kern.mjs:76-82`) met `leesCareMomenten` (`regels/routes.mjs:31-38`). De rij zelf maakt de ronde (`care/ronde.mjs:51-53`).
- **Regels:** een ticketmoment (onderhoud, onboarding, certificaat) met een ticket staat niet op Open (`regels/kern.mjs:79`). De zin komt uit de code (`geen_adres`, `geen_mailbox`, `werk_nog_linear`), anders uit het concept, de stand van het rapport bij een Health Check of de soort (`regels/kern.mjs:81`, `regels/kern.mjs:147-157`). Een project met soort `care`, een offerte op akkoord en geen contract geeft een rij `contract` (`regels/routes.mjs:35-38`).
- **Gegevens:** leest `care_moment`, `care_contract`, `care_rapport`, `klant`, `project`, `offerte`.
- **Toets:** `care/toets.mjs:139`, `care/toets.mjs:147`.
- **Zekerheid:** `[gecontroleerd]`; de regelmotor zelf hoort bij de module regels-en-ketens en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `care_moment` (regel), `leesCareMomenten` | `regels/kern.mjs:76`, `regels/routes.mjs:31` |
