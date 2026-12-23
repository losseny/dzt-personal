# Concept: antwoord aan Mahir op de vragen van het cyberteam van Evos

- **Wat het is:** antwoord van Losseny op vraag 3 tot en met 8 van het cyberteam van Evos over offerte OF-202626 (DZT Care met Neryx)
- **Aan / cc:** Mahir; cc Jona, zoals in de draad van Mahir (Losseny, 23 december 2026: *"als de originele mail thread dennie niet in de cc heeft dan hoef je het ook niet toe te voegen"*)
- **Reageert op:** [de mail van Mahir van 23 december 2026, 10:02](mail/2026-12-22-vragen-cyberteam-offerte-of-202626.md), thread-id `1a2a2235c36d7d07`, message-id `1a2a2235c36d7d07`
- **Stand:** versie 2, **verstuurd** op 23 december 2026 om 14:07 (besluit Losseny: *"verstuurd maar"*), message-id `1a2a303b30404eee`, in de draad `1a2a2235c36d7d07`
- **Besluiten van Losseny (23 december 2026):** *"akkoord"* op de voorstellen van Claude: vraag 3 een kleinste rol samen testen; vraag 4 de feiten
  plus wat er in januari verbetert, de zwakke plekken alleen voor Mahir; vraag 5 de AI-analyse staat uit en kan voor Evos uit blijven, de
  verwerkersovereenkomst is een besluit van Dennie; vraag 6 het formulier via Mahir opvragen; vraag 8 naar Dennie; één mail aan Mahir.
- **Bronnen** [gecontroleerd 23 december 2026]: de code van Neryx (lokale `main`, commit `c264a95`): `agent/agent/collectors/milestone.py`,
  `agent/agent/collectors/actions_vms.py`, `scripts/install-agent.ps1`, `docs/ARCHITECTURE.md`, `infra/backup/`,
  `server/services/ai_analysis/` en `server/services/neryx/pseudonymise.py`; PRO-1456 in het portaal;
  [de ingetrokken Claude-token](../../development/neryx/2026-12-21-claude-token-ingetrokken.md).
- **Niet zeker** [onbekend]: of bij het stellen van vragen via Neryx de uitvoer ook vooraf wordt vervangen (in `remote_claude*.py` niet gevonden).

## De mail

Hoi Mahir,

Vraag 3, de rechten in Milestone
De agent van Neryx verbindt met de Management Server via MilestonePSTools en logt in met Windows-authenticatie, standaard als SYSTEM. Voor het bewaken leest hij alleen: camera's, hardware, status, events, licenties, opslag en de auditlog. Voor de herstelacties schrijft hij wel, bijvoorbeeld een camera uit en aan zetten, een opname starten, een alarm bevestigen, firmware bijwerken en camerawachtwoorden lezen of zetten. Bij onze installaties staat de agent nu in de rol Administrators. Een kleinere rol hebben we nog niet vastgesteld of getest. Mijn voorstel is dat we die samen uitzoeken op het systeem op kantoor: eerst een rol met alleen lezen, daarna per herstelactie welk recht erbij moet. Als jij uitzoekt wat Express+ toelaat, weten we meteen of het daar ook kan.

Vraag 4, hosting, back-up en testen
Neryx draait op een eigen server bij ons op kantoor in Nederland, niet bij een hostingpartij. Van buiten is hij alleen bereikbaar via een versleutelde tunnel van Cloudflare, en het beheer gaat via onze eigen VPN. De database gaat elke nacht versleuteld naar opslag in de EU en wordt acht dagen bewaard. Op 20 december hebben we een back-up teruggezet om het te testen, zonder fouten. Mislukt een back-up, dan krijgen we een melding. Bij elke wijziging aan de software lopen automatische tests.

Wat je beter niet zo aan Evos doorgeeft, maar wel moet weten: de back-up loopt pas sinds 18 december, het is één server zonder uitwijkplek, alleen de database wordt geback-upt en de sleutel om een back-up terug te zetten staat nog op één plek. Dat ga ik nog oplossen.

Vraag 5, de AI-analyse
Neryx gebruikt daarvoor Claude van Anthropic. Voordat er iets naar Anthropic gaat, vervangt Neryx namen, IP-adressen, serienummers en wachtwoorden door codes. De bewaking en de meldingen werken zonder AI. Op dit moment staat de AI-analyse uit, omdat de login die Neryx gebruikte op 3 december is ingetrokken (zie mijn mail van 21 december). Er gaat nu dus niets naar Anthropic. Voor Evos kan de AI-analyse uit blijven. Dat kan nu alleen voor alle klanten tegelijk; per klant uitzetten moeten we nog bouwen.

Intern: die login hing aan het abonnement van Amine, en daar hoort geen verwerkersovereenkomst bij. Zetten we de AI-analyse weer aan, dan moet dat via een zakelijk account van DZT met zo'n overeenkomst. Dat is een besluit van Dennie. Verder weet ik nog niet zeker of bij het stellen van vragen via Neryx ook alles vooraf wordt vervangen. Dat zoek ik uit.

Vraag 6, de Cloud Risk Assessment
Het formulier zat niet bij de mail. Wil jij het bij Tom opvragen? Dan vul ik het in, met de antwoorden op vraag 4 en 5 als basis.

Vraag 7 en 8
Vraag 7 is voor jou en Jona. Vraag 8 gaat over de offerte en is dus voor Dennie. Omdat we vraag 3 eerst moeten testen, lijkt het me goed om Evos te laten weten dat het langer duurt dan 27 december.

Groet,
Losseny

## Opmerkingen van Losseny

- **Versie 1** (23 december 2026): *"1. nee voor nu naar alleen mahir. en als de originele mail thread dennie niet in de cc heeft dan hoef je het ook niet toe te voegen. 2. oke maar zet dat ga ik nog oplossen in plaats van dat ik het in januari ga oppakken 3. oke"*. Verwerkt in versie 2: geen cc aan Dennie, "Dat ga ik nog oplossen", en de zin aan Dennie omgezet naar "Dat is een besluit van Dennie".
