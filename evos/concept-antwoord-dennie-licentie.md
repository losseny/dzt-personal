# Concept: antwoord aan Dennie over de licentie van Evos in het portaal

- **Wat het is:** antwoord van Losseny op Dennie, 11 december 2026, 13:31: *"Willen jullie dit checken in de portal of we
  de licentie nu al hebben? Anders wordt de 15de alsnog voor niks."* ([mail](mail/2026-12-11-milestone-licentie-slc-dennie.md),
  thread-id `1a2651665932b727`; aan Jona, Mahir en Losseny). Niemand had op 12 december 2026 geantwoord.
- **Gevonden** (Claude, 12 december 2026): op de projectpagina "Extra PTZ-camera CAM14-RTO" (schermafdrukken van Losseny,
  ook met "Meer" open) staat geen blok "Licenties en Care Plus". Volgens de code verschijnt dat blok alleen als het
  portaal een licentie voor het project of de klant kent (`~/Projects/dzt-portal/werk/scherm.js:2092`). Het logboek
  heeft na 11 december 2026 geen bevestiging van Milestone; PRO-1322 staat op wacht; go/no-go PRO-1490 bij Jona,
  uiterlijk 14 december 2026.
- **Geschreven met** de skill `schrijf-mail`. **Opgesteld door:** Claude, 12 december 2026, na de vraag van Losseny
  (*"wilt dennie geen antwoordt op die evos licentie dat we moesten uitzoeken op de portaal"*).
- **Verstuurd** door Claude op verzoek van Losseny (*"verstuur de evos mail ook"*), zaterdag 12 december 2026 (bericht `1a26ac9207e7f153`, thread `1a2651665932b727`, aan Dennie, cc Jona en Mahir), versie 3.
- **Stand:** versie 3. **Als concept in Gmail gezet** door Claude, 12 december 2026, op verzoek van Losseny, in de thread `1a2651665932b727`, aan Dennie, cc Jona en Mahir, concept-id `r5332347854207835861`. Niet verstuurd; versturen doet Losseny.
- **Opmerking Losseny op versie 1** (12 december 2026): *"vertel hoe en wat ik heb onderzocht om tot deze info te komen"*. Op versie 2, over de zin over Jona en PRO-1490 (de taak is in een Claude-sessie gemaakt; volgens de taak controleert Jona en beslist Dennie): *"laat de zin gewoon weg"*.

---

**Aan:** Dennie
**Cc:** Jona, Mahir
**Onderwerp:** Re: Fwd: Fwd: Evos: Milestone-licentie (SLC) overzetten naar DZ Technologies

Hoi Dennie,

In het portaal staat nog geen licentie van Evos.

Wat ik heb nagekeken:
- De projectpagina van "Extra PTZ-camera CAM14-RTO", ook onder Meer. Het blok "Licenties en Care Plus" staat er niet. In
  de code van het portaal heb ik gezien dat dat blok alleen verschijnt als er voor het project of de klant een licentie
  bekend is. Er is dus geen licentie of Care Plus van Evos binnengekomen.
- Het logboek van het project: de laatste regels zijn van 11 december, met de reminder aan Sam en Fleur en het concept
  voor BusinessCom. Een bevestiging van Milestone staat er niet in.
- De licentieketen: de overdracht van de SLC (PRO-1321) staat op bezig, de inkoop (PRO-1322) op wacht. De quote van
  BusinessCom (PRO-1489) staat nog open.

Groet,
Losseny
