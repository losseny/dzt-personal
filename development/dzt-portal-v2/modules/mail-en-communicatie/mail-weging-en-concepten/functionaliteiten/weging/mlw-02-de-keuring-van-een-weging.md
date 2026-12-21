# MLW-02 De keuring van een weging

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de code keurt het antwoord van het model voordat er iets wordt bewaard. Het model levert; de code houdt tegen wat niet klopt of niet na te lezen is.
- **Stand in v1:** aan zodra de weegronde draait (MLW-01); geen eigen flag (`mail/weging.mjs:217-257`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; onderdeel van de weegronde.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** functie `keurWeging` (`mail/weging.mjs:217-257`), met `voorHem` (`mail/weging.mjs:211-212`), `nieuweTekst` (`mail/weging.mjs:199-203`) en `echteDag` (`mail/weging.mjs:52`).
- **Regels:**
  - Alleen labels die echt in de prompt stonden, elk één keer; hooguit vijftig regels uit het antwoord (`mail/weging.mjs:224-228`).
  - Een onbekende bak wordt todo met keuring `ongeldige_bak` (`mail/weging.mjs:229`). Spam bij beschermde mail of een collega wordt todo met `spam_beschermd` (`mail/weging.mjs:230`).
  - Urgent alleen bij todo, nooit bij een automatische afzender (`isAutomaat`) en alleen met een bewijszin van minstens acht tekens die letterlijk in tekst of onderwerp staat; anders `urgent_zonder_bewijs` (`mail/weging.mjs:232-236`).
  - De vraag moet letterlijk in de nieuwe tekst van het nieuwste bericht staan (niet in een citaat), minstens acht tekens, niet bij spam (`mail/weging.mjs:240`).
  - Soort alleen uit een vaste lijst en niet bij spam; het soortbewijs moet letterlijk in tekst of onderwerp staan, op één regel, 8 tot 300 tekens, zonder link (`mail/weging.mjs:243-246`).
  - Dag en berichtdag alleen bij soort `agenda` en alleen als echte kalenderdatum (`mail/weging.mjs:247`, `mail/weging.mjs:52`).
  - Privé is het oordeel van het model of de vaste privétoets `lijktPrive` op onderwerp en vraag (`mail/weging.mjs:250`, `mail/acties.mjs:94-98`).
  - Reden hooguit 120 tekens en taak hooguit 110, zonder links (`mail/weging.mjs:251-252`).
  - `voor_hem`: niet alleen in Cc, of in de aanhef of aan het begin van de zin aangesproken met de voornaam uit het eigen adres (`mail/weging.mjs:193`, `mail/weging.mjs:206-212`, `mail/weging.mjs:483`).
- **Gegevens:** geen eigen tabel; de uitkomst gaat naar `mail_weging` (MLW-01).
- **Toets:** `mail/toets.mjs:656`; `mail/toets.mjs:2846` (datacheck 21 okt: alleen Cc, automaten).
- **Zekerheid:** `[gecontroleerd]`. `nieuweTekst` hangt af van `mailweergave.js` (`mail/weging.mjs:53`, `mail/weging.mjs:197`), hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurWeging`, `voorHem`, `aanhefVan`, `naamVan` | `mail/weging.mjs:217`, `mail/weging.mjs:211`, `mail/weging.mjs:206`, `mail/weging.mjs:193` |
| `lijktPrive`, `isAutomaat`, `alleenInCc` | `mail/acties.mjs:94`, `mail/acties.mjs:110`, `mail/acties.mjs:102` |
