# MLW-09 Mailacties keuren en vastleggen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de weging bepaalt de code per gewogen gesprek welke actie het systeem uit eigen beweging zou nemen: een todo (met domein DZT, Sales of Finance), een teamticket, het factuurlabel, een afsluitconcept, een agenda-item, een order. Elke actie wordt één keer per sleutel per gesprek vastgelegd, in de schaduw of als gepland voor de uitvoerder.
- **Stand in v1:** per sleutel een stand `uit`, `schaduw` of `aan` in `mail_actie_beleid` (`mail/acties.mjs:206-207`); de eerste sleutels beginnen op schaduw, `ter-info` op uit (`migraties/118-mail-acties.sql:16-17`). Staat alles uit, dan doet de ronde niets (`mail/acties.mjs:207`). Het uitvoeren staat in `mail/notion-todo.mjs` (module mail-naar-werk). `[gecontroleerd]`.
- **Wie:** geen gebruiker. Het beleid zet alleen het eigenaarsaccount van de database (MLW-14).
- **Schermen:** de acties staan als tags in het gesprek in Command, met Ongedaan voor een gemaakte todo, afsluiting, label of planblok (`app.js:4203-4215`; route in mail-kern MLK-50).
- **Routes, functie of taak:** `actieRonde` (`mail/acties.mjs:205-354`) in de taak `mail-weging` (`server.mjs:1903-1904`); `keurActies` (`mail/acties.mjs:140-185`); `tegenhouder` (`mail/acties.mjs:120-133`).
- **Regels:**
  - Hooguit vijftig wegingen per ronde waarvan de acties nog niet bepaald zijn, oudste weging eerst (`mail/acties.mjs:248-249`).
  - Tegenhouden (vaste codes): geen bewijs (behalve bij een regel uit de regeltabel), de woordtoets per soort, geen vraag bij todo of team, privé, reclame, onbekende afzender, eerder ongedaan, al gekoppeld aan werk, Linear of een keten (behalve afwijzing), beleid uit (`mail/acties.mjs:120-133`, `mail/acties.mjs:112-116`, `mail/acties.mjs:219-220`).
  - Afzender bekend: een eerder gesprek, het eigen domein, eerder door ons gemaild, of hetzelfde domein als een eerdere mail of offerte (niet bij algemene maildomeinen); het eigen adres als afzender is nooit bekend (`mail/acties.mjs:223-227`, `mail/acties.mjs:290-291`).
  - Team: todo met deadline de volgende maandag plus een teamticket; factuur: todo Finance plus het factuurlabel (`mail/acties.mjs:151-154`).
  - Afwijzing alleen met een eigen eerder bericht in het gesprek en een verstuurde of afgewezen offerte waarvan het nummer los in het onderwerp staat (`mail/acties.mjs:168`, `mail/acties.mjs:251-252`, `mail/acties.mjs:292`).
  - Agenda alleen van een collega; de dag rekent de code uit het bewijs en moet gelijk zijn aan wat het model las, anders een todo (`mail/acties.mjs:169-179`). De lezing van de dag met `dagUitZin` en `ankerVan` uit `mail/cc-dagzin.js` staat in MLW-46 (`mail/acties.mjs:14`, `mail/acties.mjs:172-173`).
  - Order alleen uit de regeltabel; een orderbevestiging van een leverancier met `[OF-` hoort bij het dossier; altijd ook het orderlabel; het project in de titel als het zeker is (`mail/acties.mjs:18`, `mail/acties.mjs:156-167`, `mail/acties.mjs:264-272`).
  - Nooit een todo bij een automatische afzender of als hij alleen in Cc staat (`mail/acties.mjs:183-184`).
  - `MAX_PER_DAG` = 10 voor wat buiten DZT Mail schrijft zonder klik; daarbuiten vallen urgent, prijsaanvraag, potlood, planblok, heropen, offertewijziging en offerteconcept (`mail/acties.mjs:87`, `mail/acties.mjs:253-256`, `mail/acties.mjs:313`). Boven het plafond: stand `overgeslagen` met code `plafond` (`mail/acties.mjs:314-317`).
  - Stand: `schaduw` als het beleid niet aan is of de actie geen uitvoerder heeft, anders `gepland` (`mail/acties.mjs:310`, `mail/acties.mjs:314`). Id `mailactie:<sleutel>:<gesprek>`, `ON CONFLICT DO NOTHING` (`mail/acties.mjs:143`, `mail/acties.mjs:315-317`).
  - Een fout bij één gesprek zet `acties_op` met reden `fout` en blokkeert de rest niet (`mail/acties.mjs:275-281`). In het log alleen tellingen (`mail/acties.mjs:278`).
- **Gegevens:** leest `mail_actie_beleid`, `mail_weging`, `mail_threads`, `mailboxes`, `mail_messages`, `mail_actie`, `thread_work_links`, `mail_thread_linear`, `keten_mail`, `gebruiker`, `mail_regel`, `offerte`, `offerte_mail`, `project`; schrijft `mail_actie`, `mail_weging.acties_op` en `actie_reden` (`mail/acties.mjs:351-352`).
- **Toets:** `mail/toets.mjs:1109` (mailacties, schaduw); `mail/toets.mjs:1220` (mailacties echt).
- **Zekerheid:** `[gecontroleerd]`. `herkenAanvraag`, `herkenWijziging`, `keurWijziging`, `vanLeverancier` en `ALGEMEEN` zijn hier niet gelezen (`mail/acties.mjs:257-261`) `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `actieRonde`, `eenGesprek`, `keurActies`, `tegenhouder` | `mail/acties.mjs:205`, `mail/acties.mjs:285`, `mail/acties.mjs:140`, `mail/acties.mjs:120` |
| `SOORTEN`, `SLEUTELS`, `WOORDTOETS`, `MAX_PER_DAG` | `mail/acties.mjs:19`, `mail/acties.mjs:86`, `mail/acties.mjs:112`, `mail/acties.mjs:87` |
| `dagUitZin`, `ankerVan` (MLW-46) | `mail/cc-dagzin.js:972`, `mail/cc-dagzin.js:47` |
