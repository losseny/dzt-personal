# CHT-24 De ronde van het teambord: afgelopen modus weg en samenvatting na focus

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke minuut gaat een afgelopen modus weg; na een focus krijgt de collega één push met alleen het aantal chatberichten dat in die tijd binnenkwam.
- **Stand in v1:** aan: de taak draait zonder vlag (`server.mjs:2131-2135`). Zonder rijen in `teambord_modus` doet hij niets; die ontstaan alleen met het bord aan (CHT-21, CHT-23). De push hangt af van de VAPID-sleutel en de stille uren (`teambord/routes.mjs:228`).
- **Wie:** geen rol; de taak.
- **Schermen:** geen scherm; de push opent `/werk#chat` (`teambord/routes.mjs:233`).
- **Routes, functie of taak:** achtergrondtaak `teambord`, soort `regel`, interval `60e3` (`server.mjs:2131`, `achtergrond.mjs:47`); functie `teambordRonde` (`teambord/routes.mjs:215-241`).
- **Regels:**
  - Eerst weg, dan pas tellen: elke rij met `tot` op of voor nu wordt gewist; zo telt een rij nooit twee keer (`teambord/routes.mjs:216-217`, `teambord/routes.mjs:221`).
  - Alleen voor rijen met modus `focus`: het aantal berichten van anderen in gesprekken waarvan de collega lid is, gemaakt tussen `van` en `tot` (`teambord/routes.mjs:224-226`).
  - Met een aantal, een sleutel en buiten de stille uren: een push naar elk werktoestel dat niet verlopen is, titel `DZT Chat`, regel "<n> bericht(en) tijdens je focus", tag `chat-focus`; nooit tekst of naam (`teambord/routes.mjs:228-236`).
  - Een focusblok uit de agenda zonder Dringend heeft geen rij en dus geen samenvatting (`teambord/routes.mjs:217`).
  - In de stille uren of zonder sleutel gaat de rij toch weg; de samenvatting komt niet later alsnog (`teambord/routes.mjs:221`, `teambord/routes.mjs:228`) `[gecontroleerd]`.
  - In het log alleen tellingen en standen per id (`server.mjs:2133`).
  - Het register `elke` laat nooit twee rondes tegelijk lopen (`server.mjs:1740-1743`).
- **Gegevens:** wist uit `teambord_modus`; leest `chat_bericht`, `chat_lid`, `push_toestel`, `app_users`; schrijft `push_toestel.verlopen`.
- **Toets:** `teambord/toets.mjs:115-125` (nog niets voorbij, na afloop weg met alleen het aantal, nooit twee keer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teambordRonde` | `teambord/routes.mjs:219` |
| `elke('teambord', …)` | `server.mjs:2131` |
