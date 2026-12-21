# MLK-25 De vaste regels uit het CC

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder model zet een vaste regel ruis (nieuwsbrief, automatische afzender, agenda-antwoord, afwezigheidsbericht, Gmail-tabblad Reclame of Sociaal) in Ter info. Bescherming gaat voor: een bekende relatie, een gesprek waarin de gebruiker zelf schreef, een collega in Aan of Cc, of geld-, inlog- en beveiligingswoorden houden het gesprek in Todo.
- **Stand in v1:** aan; geen vlag. De regels draaien in elke tik van `mail-sync`, dus alleen als `mail.gmail` aan staat en Gmail is ingericht (`server.mjs:1846-1853`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de server, per actor met een grant (`mail/regels.mjs:125-127`).
- **Schermen:** geen eigen scherm; de reden staat in de kaart en de werklijst (`mail/werklijst.mjs:71`).
- **Routes, functie of taak:** `deelIn(db, { max: 500 })` in de taak `mail-sync` (`server.mjs:1853`, `mail/regels.mjs:93-141`); `regelOordeel` (`mail/regels.mjs:64-86`).
- **Regels:** de volgorde is eerst bescherming (poort B), dan ruis (poort A), anders `rest` (`mail/regels.mjs:6-7`, `mail/regels.mjs:66-85`). De patronen staan in `CAMPAGNESPOREN`, `BESCHERMD`, `AUTOMATISCHE_AFZENDER`, `AGENDABERICHT`, `AUTOMATISCH`, `UITNODIGING`, `DEELNAMELINK`, `GMAIL_APART` (`mail/regels.mjs:14-55`). Een uitnodiging blijft in Todo (`mail/regels.mjs:46-51`, `mail/regels.mjs:79`). Een regel zet nooit Spam en overschrijft nooit een keuze van de mens (`mail/regels.mjs:9-10`); een eigen afzenderregel gaat voor (`mail/regels.mjs:124-128`). Alleen rijen met bron `regel` worden bijgewerkt; geen regel meer haalt een eerdere regel-uitkomst weg, behalve na Klaar (`mail/regels.mjs:128-132`). Per gesprek één stand per inhoudsversie in `mail_regel_stand` (`mail/regels.mjs:105-106`, `mail/regels.mjs:134-136`). Hooguit 500 gesprekken per aanroep (`server.mjs:1853`). Bekende relatie = de mailbox schreef ooit aan dit adres, of het is een collega (`mail/regels.mjs:98-99`, `mail/regels.mjs:114`). De tekst wordt tot 40 000 tekens bekeken (`mail/regels.mjs:70`, `mail/regels.mjs:102`). In het log alleen tellingen (`server.mjs:1854`).
- **Gegevens:** schrijft `mail_bak`, `mail_regel_stand`; leest `mail_threads`, `mailboxes`, `mail_messages`, `mailbox_grants`, `mail_afzender_regels`.
- **Toets:** `mail/toets.mjs:602` (vaste regels uit het CC).
- **Zekerheid:** `[gecontroleerd]`. De herkomst van de patronen (`ketting-cc`) staat buiten de repo.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `regelOordeel`, `deelIn`, `beschermdDoor`, `campagnespoorIn`, `lijktUitnodiging`, `AUTOMATISCH` | `mail/regels.mjs:64`, `mail/regels.mjs:93`, `mail/regels.mjs:57`, `mail/regels.mjs:58`, `mail/regels.mjs:51`, `mail/regels.mjs:44` |
