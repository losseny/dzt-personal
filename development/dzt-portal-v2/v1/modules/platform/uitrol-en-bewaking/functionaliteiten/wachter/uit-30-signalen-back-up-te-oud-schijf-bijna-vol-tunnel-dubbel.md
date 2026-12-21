# UIT-30 Signalen: back-up te oud, schijf bijna vol, tunnel dubbel

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk halfuur kijkt de wachter naar drie signalen: de nieuwste dump is te oud, er is weinig ruimte op de schijf of de tunnel heeft meer dan één connector. Per nieuw signaal gaat één mail. De wachter verandert zelf niets aan de back-up of de tunnel.
- **Stand in v1:** aan, onder de schakelaar van de mail (UIT-31).
- **Wie:** dezelfde vaste ontvanger als UIT-27.
- **Schermen:** geen scherm; een mail.
- **Routes, functie of taak:** geen route; `signaalMeting` (`wachter.mjs:339-346`), `signaalStand` (`wachter.mjs:133-139`), `signaalVolgende` (`wachter.mjs:142-149`), het blok in `ronde` (`wachter.mjs:424-433`).
- **Regels:**
  - De controle loopt als de vorige minstens 30 minuten geleden was (`wachter.mjs:425`).
  - Back-up: de wijzigingstijd van `dzt_uren.dump` in de nieuwste dagmap van `backup/` is ouder dan 6 uur. Is er geen dagmap, dan telt de tijd als 0 (`wachter.mjs:342`, `wachter.mjs:135`, `wachter.mjs:42`).
  - Schijf: minder dan 5 GB vrij op `C:/` (`wachter.mjs:343`, `wachter.mjs:136`).
  - Tunnel: `cloudflared tunnel info --output json ketting-cc` geeft meer dan één verbinding; het pad van `cloudflared` is een vaste waarde (`wachter.mjs:338`, `wachter.mjs:344`, `wachter.mjs:137`).
  - Een deel dat niet te lezen is, is onbekend; een signaal dat al stond blijft dan staan (`wachter.mjs:340`, `wachter.mjs:144`).
  - Eén mail met alle nieuwe signalen, binnen de grenzen van UIT-27; geen mail als het weer goed is (`wachter.mjs:145-148`, `wachter.mjs:427`). Mislukt het versturen, dan blijven de signalen als niet gemaild staan (`wachter.mjs:432`).
  - Een nieuw signaal komt als `signaal` in het log (`wachter.mjs:429-430`).
  - De wachter leest de map `backup/` naast het script, niet de waarde van `UREN_BACKUP_MAP` (`wachter.mjs:341`, `backup.mjs:22`).
- **Gegevens:** geen tabellen; `logs/wachter-stand.json` (`sig`).
- **Toets:** `wachter-toets.mjs:84`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `signaalMeting`, `signaalStand`, `signaalVolgende` | `wachter.mjs:339`, `wachter.mjs:133`, `wachter.mjs:142` |
| De teksten van de signaalmail | `wachter.mjs:211-220` |
