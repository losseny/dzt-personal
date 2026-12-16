# MY Sherpa, eerder plan: het runbook van Dennie

> **Status:** vervangen (niet meer uitvoeren). De laatste plannen: [update naar v7](../plan-update-naar-v7.md) en
> [verhuizing naar de nieuwe NUC](../plan-verhuizing-nieuwe-nuc.md).
>
> Afgesplitst van [my-sherpa.md](../../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2k. Het runbook en de scripts van Dennie (9 december 2026) gaan voor

*Bronnen:* de mail van Dennie van 9 december 2026, 15:35
([../../mail/2026-12-09-net2-migratie-runbook-scripts-volgorde-dennie.md](../../mail/2026-12-09-net2-migratie-runbook-scripts-volgorde-dennie.md)),
en het runbook voor de Sherpa
([../../bronnen/2026-12-09-runbook-net2-migratie-nieuwe-nuc.md](../../bronnen/2026-12-09-runbook-net2-migratie-nieuwe-nuc.md)),
binnengehaald op verzoek van Losseny, 9 december 2026.

- **Werkwijze:** het runbook van 9 december 2026 (fase 0 tot en met 6, terugvalplan, oplevering) **vervangt het eigen
  draaiboek in §2j** (Gevonden, Claude, 9 december 2026: zelfde kern, maar uitgebreider). §2j blijft staan voor de
  geschiedenis.
- **Scripts:** `DZT-Net2Migrate-v1.0.ps1` (fasen Inventory, Package, Compare, PingAcus) en `DZT-Net2UserExport-v1.1.ps1`,
  in `dz-technologies-dev/milestone-toolkit`, map `engines/Access Control/` (PR #3, branch `feature/access-control-engine`,
  nog niet samengevoegd). **Nog niet in het veld getest**; de Sherpa is de eerste toepassing (Dennie). Dennie wil de
  uitvoer van Inventory op de oude NUC eerst zelf zien.
- **Kennisbank** (alle drie **Ongetest**): "Paxton Net2-server verhuizen naar nieuwe hardware", "Paxton Net2 upgraden naar
  v7", "Net2 Create copy stopt SQL en de Net2-services".
- **Nieuw ten opzichte van §2j:** inventaris en gebruikersexport vooraf; schermafdrukken van alle tabbladen van de Server
  Configuration Utility (gaan niet mee); na Create copy nakijken of SQL en Net2 weer draaien (bij Alaiya niet); Compare
  met GO of NO-GO; PingAcus; SQL en de diensten op de nieuwe NUC op automatisch met herstelacties; Defender-uitzonderingen;
  slaapstand uit; drie opties als 6.00.7619 niet te krijgen is (Paxton support, eerst in-place upgraden, of schoon
  installeren en de 42 gebruikers opnieuw invoeren).
- **Nieuwe gegevens uit het runbook** (niet zelf nagekeken):
  - Hostnaam oude NUC: `MY815-Paxton001` (in §2h stond `MY815-Paxton`; [onbekend] welke klopt; nakijken met `hostname`).
  - Switchpoorten: oude NUC 1/0/42, controllers 1/0/45 (LD Crew Entrance, `.85`) en 1/0/47 (MD Crew Entrance, `.86`), op
    `MY815_CCTV_ASW001`.
  - Een mogelijke derde controller **MEC**, zonder bekend adres; bestaan nog te bevestigen bij de boot.
  - Een Axis P8221-deurintercom op `.95`, niet gekoppeld aan Net2.
  - De Milestone-server (`.15`) en de CCTV-NUC's (`.70` tot `.72`) in hetzelfde VLAN, als springplank.
- **Open (fase 0 van het runbook):** installatiebestand 6.00.7619.6120 (O-1), Net2 6.00 op Windows 11 24H2 (O-2),
  "deuren op open" (O-3), MEC, operator met System Engineer- of Supervisor-rechten, lokaal beheeraccount, scripts naar
  `C:\DZT\` op beide NUC's, overdrachtsmap, hostname en switchpoort nieuwe NUC, avond en iemand aan boord.
- **Stand 9 december 2026:** de NUC's waren 's ochtends offline; 's middags weer online, Losseny kan op beide (gezegd door
  Losseny, 9 december 2026). Het runbook noemt nog "offline".
