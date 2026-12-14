# Concept: bericht aan Dennie over de Net2-update van de Sherpa (14 december 2026)

- **Wat het is:** verslag aan Dennie dat de Sherpa op Net2 v7 draait (fase D, stap 3 van §2s in [my-sherpa.md](my-sherpa.md)).
- **Aan:** Dennie; kanaal (mail of app): [onbekend].
- **Stand:** versie 2 (14 december 2026): de zin over de camera aangepast na het antwoord van de CTO; alleen de camera LD is
  bekeken, dus enkelvoud (correctie Claude); **niet verstuurd**.
- **Na te lopen door Losseny vóór verzenden:** ~~of de kopie van v7 ook op kantoor staat~~ (bevestigd door Losseny,
  14 december 2026: *"ja, de kopie van v7 staat op kantoor"*); of de zin over de registerfout erin moet: open.
- **Opmerkingen van Losseny:** nog geen.

---

Hoi Dennie,

De Sherpa draait op Net2 v7 (7.0.16916.3243). Ik ben via 6.07.13622 gegaan, zoals Paxton aangaf. Vooraf heb ik alle instellingen en de Triggers and Actions vastgelegd en een kopie van de database naar kantoor gezet. Daarna heb ik de controllers losgekoppeld, de twee updates gedaan en de controllers weer aangesloten. Ze hebben de nieuwe firmware en staan allebei online.

De CTO heeft aan boord getest: arm-en en disarm-en via de Crestron werkt, en de tags werken op beide deuren. De nameting na de update is gelijk aan die van vrijdag (44 gebruikers, 42 kaarten, 2 controllers) en er komen weer events binnen. CrewBoard heb ik uitgeschakeld, omdat ze het niet gebruiken. De SQL-dienst staat nu op automatisch starten. Van zowel 6.00 als v7 staat een kopie op kantoor.

In Net2 geeft de camera bij de LD crew entrance een scriptfout in plaats van beeld, maar dat gebruiken ze niet: ze kijken via Milestone of de Crestron. Wat nog openstaat: het reservepaneel van Entry staat nog op 2.18 en werk ik bij na de verhuizing naar de nieuwe NUC. Je registerfout in het script komt onder v7 niet meer voor, want de JSON werd nu wel geschreven.

Groet,
Losseny
