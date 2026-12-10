# Mail: Neryx: PoE-reboot camera via switch, plan pilot Sea Huntress

- **Van:** Dennie Zaad · **Aan:** Losseny, Jona · **Cc:** geen
- **Datum:** donderdag 10 december 2026, 14:14 (Nederlandse tijd)
- **Gmail:** "Neryx: PoE-reboot camera via switch, plan pilot Sea Huntress", thread `1a26017dd7bfd2cf`
- **Opgehaald door:** Claude, 10 december 2026, op verzoek van Losseny ("haal eerst mijn mail binnen", "eerst even vastleggen dan")
- **Waarom het hier staat:** taak voor Losseny (stap 3: de gaten dichten op een branch, met tests); zie [taken.md](../taken.md) taak 7.
- **Weggelaten:** de handtekening; verder ongewijzigd.

---

Neryx
Camera offline, PoE-poort herstarten: plan

Hoi Losseny en Jona,

Idee uit het veld: als een camera offline gaat, de PoE-poort op de switch
laten herstarten. Sea Huntress is de beste pilot, daar staat een Cisco
switch. Ik heb in de Neryx-repo gekeken wat er al is. Goed nieuws: het
meeste staat er al, maar het werkt nu niet van begin tot eind.

Wat Neryx al heeft

   - *Switch-collector* (agent/collectors/switch.py): leest via SSH de
   MAC-tabel van Cisco CBS / CS-1300 / Catalyst en koppelt camera aan poort
   - *Runbook PB-01 Camera offline*: ping, VAPIX-check, VAPIX-restart, dan
   PoE-reboot, dan escaleren. Max 5 runs per dag
   - *PoE-actie set_poe*: power inline never / no power inline never, met
   host-key pinning en een check tegen command-injectie op de poortnaam
   - *Risicoklasse R2*: buiten een first-response- of onderhoudsvenster
   moet een mens het goedkeuren

Wat ontbreekt (daarom werkt het nu niet)

   - *Credentials komen niet bij de actie.* De server geeft alleen
   switch_port mee (runbook/context.py); _poe_action verwacht ook host, user,
   password en host_key. Gevolg: de PoE-stap eindigt altijd als 'skipped'.
   - *Voorstel:* de agent vult die uit zijn eigen cctv_switch-config, zodat
   wachtwoorden lokaal blijven. Plus cctv_switch_host_key toevoegen aan de
   config.
   - *Poortnaam.* set_poe maakt 'gi{port}'. Klopt voor CBS, niet voor
   Catalyst (gi1/0/7). Beter: de iface uit de MAC-tabel opslaan en gebruiken.
   - *Uplink-bescherming.* Een poort met meerdere MAC's (uplink, andere
   switch) nooit cyclen. Plus een allowlist per site: alleen bevestigde
   camerapoorten.
   - *Teller per camera.* Max 5 runs per dag geldt nu per runbook. Per
   camera 1 of 2 pogingen, daarna cooldown. Nog te verifiëren hoe het nu
   precies telt.

Plan pilot Sea Huntress

   1. Jona: inventarisatie switch (model, firmware, SSH aan, account, host
   key). Past bij de open nulmeting SER-162.
   2. Jona: cctv_switch aanzetten in de agent en controleren of elke camera
   op de juiste poort staat in de topologie.
   3. Losseny: de gaten hierboven dichten op een branch, met tests
   (test_switch_collector.py bestaat al).
   4. Eerste twee weken: elke PoE-reboot met goedkeuring van DZT (R2-gate
   zoals nu).
   5. Daarna go/no-go door Losseny: automatisch binnen het
   first-response-venster, of goedkeuring houden.
   6. Dennie: schriftelijk akkoord van Sea Huntress (kapitein/ETO) voor
   automatische PoE-reboots, en opnemen in de Care-voorwaarden.

*Grenzen*
Alleen camerapoorten op de allowlist, nooit uplinks of servers
Elke actie gelogd en gemeld, per site uit te zetten
Alleen waar DZT het netwerk beheert of schriftelijk akkoord heeft

Dit is meteen het eerste testitem voor de intake met go/no-go waar ik
eerder over mailde. Kunnen jullie aangeven wanneer stap 1 en 3 passen?
