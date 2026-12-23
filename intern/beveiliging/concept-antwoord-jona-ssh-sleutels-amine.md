# Concept: antwoord aan Jona over de SSH-sleutels van Amine

- **Wat het is:** antwoord van Losseny op de drie vragen van Jona over de SSH-sleutel van Amine op Henz, MY Sea Huntress, Harlem en office-desktop
- **Aan / cc:** Jona; cc Dennie, zoals in de draad
- **Reageert op:** [de mail van Jona van 22 december 2026, 17:54](mail/2026-12-22-ssh-sleutels-amine-jona.md), thread-id `1a29ead64ceafe76`
- **Hoort bij:** SER-947 en SER-948 (Jona), SER-949 en SER-950 (Losseny), hoofdticket SER-961; nr 2, 61 en 77 in [de prioriteiten](../../planning/prioriteiten.md)
- **Stand:** versie 4, 23 december 2026, als concept in Gmail (concept-id `r5676402609736777852`, in de draad `1a29ead64ceafe76`), niet verstuurd. Losseny bevestigde: *"ja ik heb de laptop"*
- **Besluit van Losseny (23 december 2026):** *"oke stel de mail op"* na de voorstellen van Claude: de sleutel nu weghalen zonder eerst een DZT-sleutel,
  en Headscale eerst zelf nakijken. Het moment met Jona is nog niet gekozen.
- **Bronnen** [gecontroleerd 23 december 2026]: de code van Neryx: `scripts/install-agent.ps1` regel 210 tot en met 222 (de sleutel in
  `administrators_authorized_keys` en in `$env:USERPROFILE\.ssh\authorized_keys`, poort 22 open op alle profielen), commit `fb59683` (16 september 2026)
  en `d6446a6` (24 november 2026, sleutel uit het script), `agent/agent/remote_shell.py` regel 1 tot en met 8, `docs/ARCHITECTURE.md` rond regel 242 tot
  en met 266, `infra/headscale/config/acl.hujson` (Amine enige beheerder, stand 27 november 2026); de mail van Amine van 24 november 2026 (Gmail,
  thread `1a208dbaecb4b173`, bericht `1a20da91242df917`) met het commando dat alleen in `C:\ProgramData\ssh` kijkt; de tickets SER-947 tot en met 950.
- **Niet nagekeken** [onbekend]: de stand van Headscale op de server; of Amine nog een kopie van zijn privésleutel heeft.

## De mail

Hoi Jona,

Niets gebruikt die sleutel nog. Ik heb het nagekeken in de code van Neryx: de bewaking loopt via de tunnel van Cloudflare, het uitlezen dat jij deed is PowerShell die de agent zelf uitvoert, en het scherm op afstand loopt via Guacamole. Geen van drieën gaat via SSH. SSH naar de servers was alleen bedoeld als noodtoegang, en dat ging met de sleutel van Amine.

De sleutel van Amine laat ik voorlopig staan. De bijbehorende privésleutel staat waarschijnlijk op zijn laptop, en die heb ik overgenomen, dus het is niet dringend. Ik haal hem weg als we hem omwisselen voor een DZT-sleutel. Die is er nog niet; ik maak hem (SER-948). Neryx zelf heeft SSH niet nodig, dus tot die tijd verandert er niets aan de bewaking.

Dat het commando van Amine de sleutel onder C:\Users niet vindt, komt door het installatiescript. Dat zette de sleutel op twee plekken: in administrators_authorized_keys en in de map .ssh van de gebruiker die de installatie deed. Het commando kijkt alleen in het eerste bestand, dus bij het omwisselen halen we hem op beide plekken weg.

Of Amine nog via Headscale bij de servers kan, weet ik nog niet. In de instellingen in de code is hij de enige beheerder en staat zijn laptop er nog in. Dat kijk ik eerst na op de server (SER-949), en ik laat je weten wat eruit komt.

Samen doen is goed, met office-desktop eerst. Ik kan vrijdag.

Groet,
Losseny

## Opmerkingen van Losseny

- **Versie 1** (23 december 2026): *"1. nee laat de sleutel voor nu bij het omwisselen haal ik het weg 2. waarom zouden we die poort dichten 3. akkoord 4. Dit is goed."* Verwerkt in versie 2: de sleutel blijft tot het omwisselen; de zin over poort 22 eruit (Losseny vroeg waarom, zie het gesprek); Headscale eerst nakijken blijft.
- **Versie 2** (23 december 2026): *"1. akkoord 2. ik kan vrijdag wel. zeg maar dat het goed als hij het samen wilt en niet wat je op de laaste zin hebt 3. ik maak hem 4. ik snap deze niet?"* Verwerkt in versie 3: slotzin "Samen doen is goed", vrijdag, Losseny maakt de DZT-sleutel. Punt 4 uitgelegd in het gesprek. Vrijdag is 25 december (Eerste Kerstdag); nagevraagd bij Losseny.
- **Versie 3** (23 december 2026): *"1. klopt 2. ja doe ik wel"*: vrijdag 25 december klopt; Losseny maakt de DZT-sleutel zelf. Tekst ongewijzigd.
- **Na versie 3** (23 december 2026), over de Headscale-alinea: *"het ding is de zijn key staat waarschijlijk op deze laptop. en ik heb het over genomen. Dus zo dringend is het niet om het weg te halen, dus kan wachten tot de omwisseling."* Verwerkt in versie 4: de Headscale-alinea blijft zo; de reden als zin in de tweede alinea.
