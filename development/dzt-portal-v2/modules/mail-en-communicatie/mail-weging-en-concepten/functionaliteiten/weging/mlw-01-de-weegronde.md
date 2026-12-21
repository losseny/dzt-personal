# MLW-01 De weegronde: binnengekomen mail wegen met het model

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke minuut neemt het systeem hooguit acht gesprekken met nieuwe inkomende mail en laat een model per mail een bak (todo, info, spam) kiezen, met urgent, een reden, een vraag aan de gebruiker, een soort voor de mailacties, privé en werkitems. Het oordeel wordt per gesprek bewaard. In de schaduw zet het oordeel niets; live zet het de bak, nooit over een keuze van de mens of een regel heen.
- **Stand in v1:** achter de flag `mail.weging` (beginwaarde false, `migraties/113-mail-weging.sql:20`; `mail/weging.mjs:344`). De bak zetten achter `mail.weging.live` (beginwaarde false, `migraties/113-mail-weging.sql:21`; `mail/weging.mjs:467`, `mail/weging.mjs:516-519`). Zonder `mail.weging.live` is het schaduw: het oordeel staat in `mail_weging` en wordt elders getoond. `[gecontroleerd]`.
- **Wie:** geen gebruiker; de achtergrondtaak. Alleen gesprekken van een mailbox met een verbonden Gmail-koppeling (`mail/weging.mjs:354`). Live krijgt elke gebruiker met een grant op de mailbox de bak (`mail/weging.mjs:516-517`).
- **Schermen:** geen eigen scherm. Het oordeel (bak, vraag, privé) wordt gelezen door de lijst en de werklijst van mail-kern (`mail/routes.mjs:250`, `mail/routes.mjs:254`).
- **Routes, functie of taak:** de taak `mail-weging` elke 60.000 ms (`server.mjs:1896-1919`), soort `ai` (`achtergrond.mjs:39`); functie `weegRonde` (`mail/weging.mjs:343-524`). Dezelfde taak draait daarna `actieRonde` (MLW-09), de uitvoerder en de vraag-push (andere modules), `wachtRonde` (MLW-41) en `conceptRonde` (MLW-21) (`server.mjs:1903-1912`); de stand van de taak is de eerste stap die niets opleverde (`achtergrond.mjs:73-76`).
- **Regels:**
  - Alleen gesprekken die de vaste regels niet als ruis zagen (`mail_regel_stand.poort <> 'ruis'`, `mail/weging.mjs:355`), met een inkomend bericht in de Inbox, niet in Spam of Prullenbak (`mail/weging.mjs:356-357`), van de laatste drie dagen (`DAGEN = 3`, `mail/weging.mjs:58`, `mail/weging.mjs:360`).
  - Opnieuw wegen: een nieuwe versie van het gesprek, of een oude weging zonder werkitems zolang er meer dan `RESERVE` (30) aanroepen over zijn (`mail/weging.mjs:61`, `mail/weging.mjs:360`). Nieuwe mail gaat voor, gesprekken waarin de mens de bak koos gaan achteraan (`mail/weging.mjs:361`).
  - Per gesprek gaan ook hooguit twee eerdere, nog niet gewogen inkomende berichten mee, waarop nog niet aan de afzender werd geantwoord (`mail/weging.mjs:384-394`).
  - De prompt zet elke mail tussen eigen markeringen, noemt de mailtekst data en haalt stuurtekens en nagemaakte blokgrenzen weg (`mail/weging.mjs:121-123`, `mail/weging.mjs:126-189`). Tekst hooguit `TEKST_MAX` (2500) tekens per bericht (`mail/weging.mjs:58`, `mail/weging.mjs:350`).
  - Het model is Haiku via `vraagClaudeCli` (MLW-07; `mail/weging.mjs:86`). Een fout geeft een half uur pauze en telt als fout in het dagbudget (`mail/weging.mjs:449-453`); de gesprekken komen na de pauze terug (`mail/weging.mjs:471`).
  - Het antwoord wordt gekeurd (MLW-02). Wat niet terugkomt, telt als `ontbreekt` en komt de volgende ronde terug (`mail/weging.mjs:471`).
  - Opslaan: één rij per gesprek in `mail_weging`, bij een nieuwe weging overschreven (`mail/weging.mjs:475-483`). Urgent geldt niet bij vergeten mail (`mail/weging.mjs:482`).
  - Live: `mail_bak` met bron `ai`, alleen als de bestaande rij ook van `ai` is en niet op Klaar staat (`mail/weging.mjs:516-519`).
  - In het log alleen tellingen en codes (`mail/weging.mjs:13`, `server.mjs:1898`).
- **Gegevens:** leest `mail_threads`, `mailboxes`, `gmail_connections`, `mail_regel_stand`, `mail_messages`, `mail_bak`, `keten_mail`, `feature_flag`; schrijft `mail_weging`, `mail_weging_dag`, `mail_werkitem` (MLW-03), `mail_regel_treffer` (MLW-05), `mail_afzender_schaduw` (MLW-06), `mail_bak` (live).
- **Toets:** `mail/toets.mjs:656` (weging met het model: schaduw, live, keuring).
- **Zekerheid:** `[gecontroleerd]`. Of `mail.weging` in productie aan staat is `[onbekend]`; `docs/mail/IMPLEMENTATIESTATUS.md:148` noemt "Schaduw aan" `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `weegRonde`, de query `KOP`, opslaan en live | `mail/weging.mjs:343`, `mail/weging.mjs:349`, `mail/weging.mjs:475`, `mail/weging.mjs:516` |
| `weegPrompt`, `data`, `schoon` | `mail/weging.mjs:126`, `mail/weging.mjs:123`, `mail/weging.mjs:120` |
| De taak `mail-weging`, `wegingStand` | `server.mjs:1896`, `achtergrond.mjs:73` |
