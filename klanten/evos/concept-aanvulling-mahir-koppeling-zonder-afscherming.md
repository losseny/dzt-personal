# Concept: aanvulling aan Mahir en Jona over de afscherming in de Neryx-koppeling

- **Wat het is:** rechtzetting van vraag 5 in [het antwoord aan Mahir van 23 december 2026](concept-antwoord-mahir-vragen-cyberteam.md), en een
  reactie op het testrapport van Jona
- **Aan / cc:** Mahir; cc Jona, zoals in de draad
- **Reageert op:** de draad `1a2a2235c36d7d07` (antwoord van Losseny, message-id `1a2a303b30404eee`)
- **Aanleiding:** het testrapport van Jona "Testrapport: afscherming van gegevens in de Neryx-koppeling met Claude" (artifact van Jona, 23 december
  2026; kopie in de hoofdmap van dzt-personal): alle nepwaarden kwamen leesbaar terug via de koppeling (MCP, tool `run_powershell`) op
  office-desktop, agentversie 0.6.2.
- **Gecontroleerd in de code** [23 december 2026, Neryx `c264a95`]: `server/routers/remote_mcp.py` heeft geen afscherming; die zit alleen in
  `server/services/ai_analysis/runner.py` en `server/services/neryx/pseudonymise.py` (AI-analyse, triage, configuratiecontrole, upgradeplannen).
- **Besluiten van Losseny (23 december 2026):** één mail aan Mahir met Jona in cc; *"zeg erbij dat je dat niet hoeft te delen met evos, dat fixen we
  gewoon zo snel mogelijk"*; de kanttekeningen bij het rapport kloppen; het Claude-account van Jona is zakelijk.
- **Stand:** versie 1, **verstuurd** op 23 december 2026 om 15:02 (Losseny: *"verstuur maar"*), message-id `1a2a33631469ea5e`, in de draad `1a2a2235c36d7d07`

## De mail

Hoi Mahir,

Bij vraag 5 moet ik iets rechtzetten. Dat Neryx namen, IP-adressen, serienummers en wachtwoorden vervangt door codes, geldt alleen voor de ingebouwde AI-analyse. Gebruik je Neryx via de koppeling in je eigen Claude, dan gaat de uitvoer zoals hij is naar Claude. Jona heeft dat vandaag getest en ik heb het in de code nagekeken: die route heeft geen afscherming. Dit hoef je niet met Evos te delen, dat lossen we zo snel mogelijk op. Houd het antwoord aan Evos bij de AI-analyse, dan klopt het.

Jona, dank voor je testrapport. De oorzaak is daarmee duidelijk, dus stap 1 kun je afvinken. Je test laat zien dat de uitvoer niet wordt afgeschermd. Omdat de neptekst al in het commando stond, wil ik ook stap 3 nog zien: dezelfde regels uit een testbestand laten lezen. Kun jij, als de aanpassing er is, alle tests opnieuw draaien? Tot die tijd houden we je advies aan: geen wachtwoorden opvragen via de koppeling.

Groet,
Losseny

## Opmerkingen van Losseny

- **Versie 1** (23 december 2026): *"1. akkoord 2. akkord 3. is niet nodig toch?? 4. oke"*. Tekst ongewijzigd; de zin "Er gaat nu dus niets naar Anthropic" hoeft niet apart rechtgezet, de eerste alinea doet dat al.
