# IDT-28 De poort: zonder ontgrendeling is het eigenaarsaccount een gewone medewerker

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de identiteit kijkt de server of het account van de eigenaar op dit toestel en dit adres ontgrendeld is. Staat het slot aan en is er niet ontgrendeld, dan verliest het account zijn eigenaarsrechten en gaan op drie adressen de eigenaarsdelen dicht.
- **Stand in v1:** schaduw als beginwaarde: `eigenaar_slot.stand` begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`). In de schaduw wordt niets geweigerd en telt de server alleen (`server.mjs:1534`). De stand in productie is `[onbekend]`.
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; niet lokaal en niet het agent-account (`eigenaarslot/slot.mjs:111`).
- **Schermen:** bij een navigatie die dicht is komt de ontgrendelpagina (IDT-29) met status 401 (`server.mjs:1536`).
- **Routes, functie of taak:** geen route; `poort` (`eigenaarslot/slot.mjs:110-116`), `beperk` (`eigenaarslot/slot.mjs:43`), `stand` (`eigenaarslot/slot.mjs:49-54`), `ontgrendeld` (`eigenaarslot/slot.mjs:74-78`); toegepast in `server.mjs:1530-1540` en op de MCP-adressen in `server.mjs:1301`.
- **Regels:** De stand is `uit`, `schaduw` of `aan` (`migraties/1530-eigenaar-slot.sql:10`) en staat 5000 ms in het geheugen (`eigenaarslot/slot.mjs:52`); zonder rij is de stand `uit` (`eigenaarslot/slot.mjs:51`). Bij `uit` of een geldige ontgrendeling verandert er niets (`eigenaarslot/slot.mjs:113`). Bij `schaduw` zonder ontgrendeling wordt niets geweigerd; de server telt hoe vaak hij zou hebben gevraagd te ontgrendelen en logt dat getal bij de eerste keer en daarna elke vijftigste keer (`eigenaarslot/slot.mjs:114`, `server.mjs:484`, `server.mjs:1534`). Bij `aan` zonder ontgrendeling wordt `ik` beperkt: het e-mailadres wordt het adres in `VERGRENDELD`, `slot` wordt `dicht` en alle permissies die op `SLOT_RECHT` passen vallen weg (`eigenaarslot/slot.mjs:32-33`, `eigenaarslot/slot.mjs:43`, `eigenaarslot/slot.mjs:115`). `SLOT_RECHT` zijn de voorvoegsels `geld`, `bank`, `factuur`, `tarief`, `amex`, `offerte`, `deal`, `kans`, `product`, `hr`, `mail`, `cc`, `koppeling`, `audit` en `beheer` (`eigenaarslot/slot.mjs:32`). Doordat het e-mailadres anders is, zegt elke controle op het eigenaarsadres in de code nee (`eigenaarslot/slot.mjs:9-10`). Op `portal.`, `app.` en `sales.` (`SLOT_ADRESSEN`, `server.mjs:319`) is dan alles dicht behalve wat op het portaal in `portaalMag` staat en een `GET` op een statisch bestand dat geen `.html` is (`server.mjs:1532-1533`): een navigatie krijgt de ontgrendelpagina met 401, de rest 401 als JSON met `slot: 'dicht'` (`server.mjs:1535-1537`). Op de andere adressen werkt het account verder als het beperkte account (`server.mjs:1532`, `server.mjs:1539`). Op de MCP-adressen is er geen ontgrendelpagina: daar gaat het beperkte account de koppeling in (`server.mjs:1300-1301`). Een ontgrendeling geldt per toestel en per adres (`eigenaarslot/slot.mjs:77`).
- **Gegevens:** leest `eigenaar_slot`, `eigenaar_ontgrendeling`.
- **Toets:** `eigenaarslot/toets.mjs:13-19` (de regel), `eigenaarslot/toets.mjs:61` (de schaduw weigert niets), `eigenaarslot/toets.mjs:120-135` (dicht zonder ontgrendeling, een ander account en lokaal merken niets).
- **Zekerheid:** `[gecontroleerd]`. De stand in productie en of er factoren zijn ingeschreven is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poort`, `beperk` | `eigenaarslot/slot.mjs:110`, `eigenaarslot/slot.mjs:43` |
| `SLOT_RECHT`, `VERGRENDELD` | `eigenaarslot/slot.mjs:32-33` |
| `SLOT_PAD`, `SLOT_ADRESSEN` | `server.mjs:318-319` |
| De toepassing na de identiteit | `server.mjs:1530-1540` |
| `maakEigenaarSlot` in de server | `server.mjs:483` |
