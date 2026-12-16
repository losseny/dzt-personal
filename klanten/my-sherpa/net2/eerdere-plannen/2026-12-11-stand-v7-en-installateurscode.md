# MY Sherpa, eerdere stand: v7 en de installateurscode

> **Status:** vervangen (niet meer uitvoeren). De laatste plannen: [update naar v7](../plan-update-naar-v7.md) en
> [verhuizing naar de nieuwe NUC](../plan-verhuizing-nieuwe-nuc.md).
>
> Afgesplitst van [my-sherpa.md](../../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2q. Stand op 11 december 2026, rond 13:40: v7, CrewBoard niet in gebruik, de installateurscode

*Vastgelegd door Claude op verzoek van Losseny ("leg dit vast en merge maar"). Gaat voor §2p waar ze verschillen. Het geldende plan staat sinds 13:50 in §2r.*

**Besluit Losseny, 11 december 2026:** *"oke dan gaan we gewoon voor v7 gelijk"*. Aanleiding: de CTO zegt dat de bemanning
CrewBoard niet gebruikt ([bron](../../bronnen/2026-12-11-whatsapp-cto-crewboard-code-en-test.md)); Paxton raadde 6.09 alleen aan
vanwege CrewBoard (SDK). **Gevolg:**
- Net2: 6.00.7619, dan 6.07.13622, dan **v7** (Paxton, 09:36: "Then upgrade to the latest"; download via
  www.paxton.info/1438). 6.09 vervalt. U4 in §2p wordt: v7 installeren.
- Entry blijft nodig: de eis van 3.0 SR4 geldt voor 6.09 en v7.
- Windows: de compatibiliteitstabel noemt v7 bij Windows 10 (de oude NUC); bij Windows 11 alleen niet. Telt bij de verhuizing
  naar de nieuwe NUC. Paxton bevestigde Windows 11 alleen voor 6.09.
- **Dennie** gaf om 11:56 akkoord op 6.09; van dit besluit weet hij nog niet (stand 13:40).

**Paxton, 13:19** ([mail](../../../../intern/tools/paxton/mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md) §3f): Entry
bijwerken vanaf de Net2-server via TeamViewer telt als lokaal (als de server in hetzelfde VLAN zit); per stap de utility van
die versie installeren en alle toestellen bijwerken; de installateurscode is altijd nodig om in te loggen; zowel buiten- als
binnenposten.

**De CTO:** kan aanwezig zijn ("yup, I can be around"); weet geen installateurscode ("let me check more of our notes"). In een
bericht van 9 december 2026 noemde hij een mogelijke engineer code voor "the doorphone" (in de bron als
`[geheim weggelaten]`; hoort in de kluis). *Waarschijnlijk* de Entry-code; zekerheid pas na een test op een Paxton
Entry-buitenpost. Losseny vraagt de CTO die test te doen en dan per toestel de firmware af te lezen.

**Bestanden** (gezegd door Losseny): Net2 6.07.13622 en 6.09 zijn gedownload op de Mac en in een map gedeeld met de
kantoor-pc waarop de TeamViewer van DZT draait. **Nog te downloaden:** Net2 v7 (www.paxton.info/1438) en de
Entry-utilities 2.19, 2.21, 3.0 SR5, 3.1 SR1 en de nieuwste (links in de mail van Paxton van 09:36, niet hier). Installeren
per stap; downloaden nu (voorstel Claude: dan geen wachttijd tussen de stappen terwijl de bemanning klaarstaat).

**Volgorde vandaag:** eerst Entry (per stap de utility, alle toestellen), daarna Net2 (U1 tot en met U7, met v7 in U4).

**Open:**
| # | Wat | Wie |
|---|---|---|
| 1 | Werkt de code van 9 december 2026 op een Paxton Entry-buitenpost? Firmware per toestel | de CTO |
| 2 | De operator voor Net2 op de server (K3) | [onbekend] |
| 3 | Dennie laten weten dat het v7 wordt | Losseny |
| 4 | Werkt een reset met het zwarte knopje zonder dat de instellingen verloren gaan? (alleen als de code niet werkt) | Paxton |
