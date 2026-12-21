# UIT-33 De eigen voordeur inrichten met Caddy en WireGuard

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de map `voordeur/` bevat wat nodig is om een eigen server voor het adres van het klantportaal te zetten, in plaats van de tunnel van Cloudflare: een script dat een Linux-server inricht, de configuratie van Caddy, twee voorbeelden voor WireGuard en een leesmij met de stappen.
- **Stand in v1:** klaargezet. `voordeur/LEESMIJ.md:24` noemt fase 2 "klaargezet, nog niet ingericht" (stand 18 november 2026) `[alleen documentatie]`; of de voordeur in productie draait is `[onbekend]`.
- **Wie:** wie root is op de nieuwe server (`voordeur/inrichten.sh:3`); de leesmij verdeelt de stappen tussen de eigenaar en Claude (`voordeur/LEESMIJ.md:46-47`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `voordeur/inrichten.sh`, `voordeur/Caddyfile`, `voordeur/wg-voordeur.conf.voorbeeld`, `voordeur/wg-dzt-uren.conf.voorbeeld`.
- **Regels:**
  - Het script vraagt de publieke WireGuard-sleutel van de machine van het portaal als argument en keurt de vorm (`voordeur/inrichten.sh:6-7`); het moet in de map met de `Caddyfile` draaien (`voordeur/inrichten.sh:8`).
  - Het installeert updates en automatische beveiligingsupdates (`voordeur/inrichten.sh:11-13`).
  - SSH alleen met sleutel; het script stopt als er nog geen sleutel in `authorized_keys` staat (`voordeur/inrichten.sh:15-18`).
  - Firewall: inkomend alles dicht behalve 22, 80, 443 (tcp) en 51820 (udp) (`voordeur/inrichten.sh:20-22`).
  - WireGuard: de voordeur krijgt `10.77.0.1/30` op poort 51820 en laat als peer alleen `10.77.0.2/32` toe; de privésleutel wordt op de server gemaakt als hij er nog niet is (`voordeur/inrichten.sh:25-38`).
  - Caddy komt uit de pakketbron van Caddy; de `Caddyfile` wordt geplaatst en gekeurd (`voordeur/inrichten.sh:40-46`).
  - Aan het eind toont het script de publieke sleutel van de voordeur en het IP-adres (`voordeur/inrichten.sh:48-51`).
  - De `Caddyfile` bedient alleen `mijn.dztechnologies.dev`; de beheer-API van Caddy staat uit (`voordeur/Caddyfile:3-7`).
  - Caddy zet HSTS, haalt de kop `Server` weg, begrenst de body op 1 MB en stuurt door naar `10.77.0.2:8096` met een kiestijd van 5 seconden (`voordeur/Caddyfile:8-27`).
  - Vier koppen van Cloudflare worden niet doorgegeven; `X-Forwarded-For` wordt overschreven met het adres van de bezoeker (`voordeur/Caddyfile:17-23`).
  - De machine van het portaal belt zelf naar buiten; alleen het verkeer naar `10.77.0.1/32` gaat door de tunnel, met een keepalive van 25 seconden (`voordeur/wg-dzt-uren.conf.voorbeeld:1-11`).
  - De leesmij noemt daarnaast stappen buiten de repo: een server huren, WireGuard voor Windows, een regel in de Windows-firewall, het blok `voordeur` in `config.json` en het omzetten van de DNS-naam (`voordeur/LEESMIJ.md:49-63`).
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de bestanden; de stand in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het inrichtscript | `voordeur/inrichten.sh:1-51` |
| De configuratie van Caddy | `voordeur/Caddyfile:1-28` |
| De voorbeelden voor WireGuard | `voordeur/wg-voordeur.conf.voorbeeld:1-10`, `voordeur/wg-dzt-uren.conf.voorbeeld:1-11` |
| De stappen | `voordeur/LEESMIJ.md:44-65` |
