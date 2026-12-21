# UIT-01 De server als geplande taak inrichten en weghalen

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een PowerShell-script registreert twee geplande taken in Windows: `DZT Uren` (draait `node herstart.mjs`) en `DZT Uren Wachter` (draait `node wachter.mjs`). Met `-uit` haalt het beide weg.
- **Stand in v1:** aan. Of de taken in productie geregistreerd zijn is `[onbekend]` (stand van de machine).
- **Wie:** wie PowerShell als beheerder draait op de server; het script weigert zonder beheerdersrecht (`scripts/taak-uren.ps1:12-13`).
- **Schermen:** geen scherm; `npm run taak` en `npm run taak-uit` (`package.json:27-28`).
- **Routes, functie of taak:** geen route; het script `scripts/taak-uren.ps1`.
- **Regels:**
  - De taak `DZT Uren` start bij het opstarten van de machine en bij aanmelden van de gebruiker; de opstarttrigger herhaalt elke 5 minuten (`scripts/taak-uren.ps1:31-35`).
  - Instellingen van de taak: herstart na 1 minuut, hooguit 3 keer; geen tijdslimiet; een tweede instantie wordt genegeerd (`IgnoreNew`); prioriteit 5 (`scripts/taak-uren.ps1:36-38`).
  - Aanmelding met het Windows-wachtwoord, gevraagd met `Read-Host -AsSecureString`, nooit als argument; het commentaar geeft als reden dat S4U niet bij DPAPI kan (`scripts/taak-uren.ps1:4-6`, `scripts/taak-uren.ps1:41-46`).
  - Een bestaande taak blijft staan tot de nieuwe geregistreerd is (`-Force`); een fout wachtwoord laat de oude ongemoeid (`scripts/taak-uren.ps1:25-26`, `scripts/taak-uren.ps1:55-58`).
  - De wachtertaak heeft een eigen tijdtrigger met herhaling van 5 minuten, een tijdslimiet van 10 minuten en dezelfde aanmelding (`scripts/taak-uren.ps1:47-54`).
  - Na het registreren stopt en start het script de taak, wacht 8 seconden en vraagt `http://127.0.0.1:8096/api/ik` op als controle (`scripts/taak-uren.ps1:62-67`).
  - Met `-uit`: eerst de wachtertaak weg, dan de servertaak stoppen en weghalen (`scripts/taak-uren.ps1:15-24`).
  - De map `C:\dzt-uren` en de taaknaam staan vast in het script (`scripts/taak-uren.ps1:9-10`).
- **Gegevens:** geen tabellen; de Taakplanner van Windows.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor wat het script doet; of de taken zo in productie staan is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Registratie van `DZT Uren` | `scripts/taak-uren.ps1:28-46` |
| Registratie van `DZT Uren Wachter` | `scripts/taak-uren.ps1:47-54` |
| Weghalen (`-uit`) | `scripts/taak-uren.ps1:15-24` |
| `npm run taak`, `npm run taak-uit` | `package.json:27-28` |
