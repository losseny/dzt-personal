# PUI-40 Melding bij Binnen: belletje en push

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij Binnen krijgen de projectleider, de uitvoerder van de regel en de eigenaar een regel in het belletje; de projectleider en de uitvoerder krijgen ook een push.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** geen gebruiker; volgt op PUI-34 en PUI-35.
- **Schermen:** het belletje (soort `ontvangst`, app `onderweg`, pad `#binnen/<id>`) en de push met titel Binnen die naar `/onderweg#binnen/<id>` opent (`ontvangst/ontvangst.mjs:129`, `ontvangst/ontvangst.mjs:245`, `inbox/inbox.js:124`).
- **Routes, functie of taak:** `meld` in de route (`ontvangst/ontvangst.mjs:125-130`); taak `ontvangst-push`, elke `60e3` ms (`server.mjs:2103-2106`), soort `regel` (`achtergrond.mjs:43`); `ontvangstPushRonde` (`ontvangst/ontvangst.mjs:233-252`).
- **Regels:**
  - Het belletje gaat naar `inbox_leider` van het project, de toegewezen persoon en de eigenaar, met de titel `Binnen: <titel> (<klant>)`; één per pakket en moment (`ontvangst/ontvangst.mjs:125-130`, `ontvangst/ontvangst.mjs:187`). Wie afvinkt krijgt er geen: `inbox_meld` slaat de handelende gebruiker over (`migraties/1222-mijn-gesprek.sql:19-23`).
  - De push: hooguit 20 pakketten per ronde met stand `binnen` zonder `gemeld`; eerst `gemeld` zetten, dan sturen (`ontvangst/ontvangst.mjs:234-238`).
  - Niet naar wie afvinkte en nooit naar de eigenaar; alleen eigen toestellen van actieve gebruikers die niet verlopen zijn (`ontvangst/ontvangst.mjs:240-243`).
  - Zonder VAPID of in een stil uur wordt de push overgeslagen en blijft het bij het belletje (`ontvangst/ontvangst.mjs:239`, commentaar `ontvangst/ontvangst.mjs:230-231`, `server.mjs:2104`).
  - Een verlopen toestel wordt gemarkeerd; het log noemt alleen ids en een code (`ontvangst/ontvangst.mjs:246-248`).
- **Gegevens:** schrijft `inbox`, `ontvangst.gemeld`, `push_toestel`; leest `projectstap`, `app_users`, `gebruiker`.
- **Toets:** `ontvangst/toets.mjs:105`, `ontvangst/toets.mjs:122`.
- **Zekerheid:** `[gecontroleerd]`; `stilUur` en `stuurPush` (`push.mjs`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meld`, `ontvangstPushRonde` | `ontvangst/ontvangst.mjs:125`, `ontvangst/ontvangst.mjs:233` |
| `elke('ontvangst-push', …)` | `server.mjs:2103` |
