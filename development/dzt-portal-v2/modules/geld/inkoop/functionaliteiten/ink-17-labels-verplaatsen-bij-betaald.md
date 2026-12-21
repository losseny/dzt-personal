# INK-17 Labels verplaatsen bij Betaald

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** staat een factuur op Betaald terwijl het onbetaald-label in Gmail nog aan hangt, dan haalt de server dat label weg en zet
  `Administratie/- Doorgestuurd (en betaald)` erbij. Gaat de factuur terug van Betaald, dan zet hij het terug. Er gaat niets naar Exact.
- **Stand in v1:** alleen met de sleutel `inkoopfactuur` op `aan`; anders status `uit` (`inkoop/exact.mjs:117-118`). Beginwaarde van
  de sleutel `schaduw` (`migraties/1059-inkoopfactuur.sql:35`).
- **Wie:** geen gebruiker; de taak `inkoop-exact`.
- **Schermen:** de melding "Label staat nog aan in de mail" in Geld › Inkoop; met `label_vast` de tekst dat de eigenaar het zelf moet
  weghalen (`sales/schermen.js:1574`).
- **Routes, functie of taak:** `labelVerplaatsRonde` (`inkoop/exact.mjs:116-135`); `verplaats` (`inkoop/exact.mjs:138-162`); in de taak
  `inkoop-exact` (`server.mjs:1978-1979`).
- **Regels:**
  - Heen: Betaald, `label_nog_aan`, nog niet door de server verplaatst, niet in de schaduw, met een Gmail-gesprek, langer dan
    `WACHT_MS` op Betaald, geen Exact-mail gepland of bezig; hooguit 20 (`inkoop/exact.mjs:120-122`).
  - Terug: niet meer Betaald terwijl de server de labels verplaatste; hooguit 20 (`inkoop/exact.mjs:123`).
  - Hooguit één poging per uur per rij (`label_poging_op`) (`inkoop/exact.mjs:120`, `inkoop/exact.mjs:123`, `inkoop/exact.mjs:126`).
  - De mailbox van de eigenaar met zijn koppeling; de inkomende berichten van het gesprek, hooguit 100; kent het portaal er geen, dan
    dat ene gesprek vers uit Gmail (`draadInkomend`) (`inkoop/exact.mjs:141-151`).
  - Zet de koppeling aan of uit volgens de vlag `mail.gmail` (`inkoop/exact.mjs:148`).
  - Geen gesprek of geen berichten: `label_poging_op` wordt `infinity` en de ronde probeert het niet meer tot een nieuwe klik op
    Betaald (`inkoop/exact.mjs:129-130`; INK-12 wist `label_poging_op`, `inkoop/inkoop.mjs:405`).
  - Twee labels op exacte naam (`FACTUURLABEL` en `DOORGESTUURD`), met teruglezen (`factuurLabel`); nooit een label maken
    (`inkoop/exact.mjs:13-14`, `inkoop/exact.mjs:153-154`).
  - Lukt het weghalen, dan `label_nog_aan` uit; lukt ook het erbij zetten, dan `label_verplaatst_op` (`inkoop/exact.mjs:159-160`).
    Terug lukt alleen als beide lukken; dan wordt `label_verplaatst_op` leeg (`inkoop/exact.mjs:155-158`).
  - Dezelfde `verplaats` draait ook na een geaccepteerde Exact-mail (INK-16) (`inkoop/exact.mjs:102`).
  - Het log bevat alleen tellingen (`server.mjs:1979`).
- **Gegevens:** leest `mailboxes`, `mailbox_grants`, `app_users`, `mail_threads`, `mail_messages`, `mail_actie_beleid`, `inkoop_exact`;
  schrijft `inkoopfactuur`.
- **Toets:** `inkoop/toets.mjs:470-512` (heen, terug, vers uit Gmail).
- **Zekerheid:** `[gecontroleerd]`. `factuurLabel` en `draadInkomend` (`mail/gmail/index.mjs`) zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `labelVerplaatsRonde` | `inkoop/exact.mjs:116` |
| `verplaats` | `inkoop/exact.mjs:138` |
| `DOORGESTUURD`, `FACTUURLABEL` | `inkoop/exact.mjs:22`, `mail/notion-todo.mjs:28` |
| `draadInkomend` | `mail/gmail/index.mjs:480` |
