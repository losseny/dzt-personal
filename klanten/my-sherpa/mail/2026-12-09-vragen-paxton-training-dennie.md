# Mail: Vragen voor de Paxton-training morgen (Net2 v7, migratie, Entry)

- **Van:** Dennie Zaad · **Aan:** Jona, Losseny · **Cc:** geen
- **Datum:** woensdag 9 december 2026, 23:58 (Nederlandse tijd)
- **Gmail:** "Vragen voor de Paxton-training morgen (Net2 v7, migratie, Entry)", thread `1a25d0800e7e3af5`
- **Opgehaald door:** Claude, 10 december 2026, op verzoek van Losseny ("haal eerst mijn mail binnen", "eerst even vastleggen dan")
- **Waarom het hier staat:** de vragen voor de Paxton-training van 10 december 2026; de prioriteit gaat over de overstap van 6.00 naar v7 bij de MY Sherpa. Zie [../net2/eerdere-plannen/2026-12-09-plan-van-aanpak.md](../net2/eerdere-plannen/2026-12-09-plan-van-aanpak.md) §2l.
- **Weggelaten:** de handtekening; verder ongewijzigd.

---

Hoi Jona en Losseny,

Morgen bij de Paxton-training zitten jullie mooi bij de bron. Hieronder de
vragen waar we voor twee lopende projecten een officieel antwoord op nodig
hebben: de Net2-migratie naar de nieuwe NUC (Losseny) en M/Y Alaiya (Net2
v7 met Suprema). Begin met de vragen onder *Prioriteit*. Noteer per
antwoord wie het zei en of er een application note of document bij hoort,
en vraag om een link of PDF.

*PRIORITEIT: migratie 6.00 naar v7 op een nieuwe pc*

   1. Kan v7 een Create copy van Net2 6.00 rechtstreeks importeren en de
   database bijwerken, of moet er een tussenversie tussen? Is dat een
   ondersteunde route?
   2. Create copy op 6.00 faalt met "Error zipping files: SkippingFile".
   Wij denken: open logbestanden van de Net2-service en een volle map Backup.
   Wat is de officiële manier om een goede Create copy te maken? Moet de Net2
   Server-service gestopt zijn, en wat neemt Create copy precies mee?
   3. Kan v7 een nachtbackup (Net2_FullDBBackup_*.BAK) terugzetten, of
   alleen de zip van Create copy?
   4. Als v7 de controllers heeft overgenomen en hun firmware heeft
   bijgewerkt: kan de oude 6.00-server ze dan nog aansturen? Kan firmware
   terug? Dit bepaalt ons terugvalplan.
   5. Na de import op de nieuwe pc: herkent Net2 bij Detect de bestaande
   controllers, IO-boards en Entry-apparaten aan hun serienummer, of ontstaan
   er dubbele records? Blijven Triggers and Actions dan aan de juiste deuren
   gekoppeld?
   6. Hoe gaat een Net2 Pro-licentie naar een nieuwe pc? Moet die opnieuw
   geactiveerd worden, en kan dat offline?

*PRIORITEIT: Net2 Entry*

   1. Werkt de huidige Entry-firmware met v7? Moeten panelen en monitors na
   een serverwissel opnieuw gekoppeld worden?
   2. Werkt het bellen van paneel naar monitor zonder Net2-server, of hangt
   het van de server af?
   3. De engineer code is onbekend. Hoe achterhaal of reset je die zonder
   de instellingen op de apparaten te verliezen?
   4. Kun je de Entry-instellingen exporteren of vastleggen met de Entry
   configuration utility, als backup vóór een migratie?

*OVERIG: v7, beveiliging en integraties*

   1. Secure Mode in v7: wat is de aanbevolen manier om een Net2-client op
   een andere pc toe te laten? Hoe stel je in de client in met welk adres hij
   verbindt (hostnaam of IP)?
   2. Na een herstart blijft "Actions pending" (162) staan terwijl de
   server Idle is. Wat betekent dat, en hoe zie je voor welke controllers die
   acties wachten?
   3. Create copy stopt SQL en de Net2-services, en die kwamen bij ons niet
   altijd vanzelf terug. Bekend probleem? Wat is de aanbevolen backup zonder
   stilstand?
   4. Triggers and Actions: kun je die exporteren of documenteren vanuit
   Net2? Is er documentatie van het databaseschema voor alleen-lezen
   rapportages?
   5. Local API: hoe werkt de licentie per integratie, wat doet Secure Mode
   met de Local API, en kan MFA uit blijven voor een service-account zoals OEM
   Client?
   6. Waar staat de Net2 Server Configuration Utility de nachtbackups neer,
   en hoe stel je logrotatie of opruimen in, zodat de map niet volloopt?

Zet de antwoorden na afloop kort in de kennisbank van het portaal (of stuur
ze naar mij), dan verwerk ik ze in het runbook voor de migratie
(portaaldocument 16) en in de artikelen over Net2 v7.

Succes morgen.
