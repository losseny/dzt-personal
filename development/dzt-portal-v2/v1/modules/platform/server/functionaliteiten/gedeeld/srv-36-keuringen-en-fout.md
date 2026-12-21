# SRV-36 Gedeelde keuringen en de fout met een code

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kleine functies waarmee routes invoer keuren en een fout met een HTTP-code gooien.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; gebruikt door de routes van bijna alle modules.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** in `hulp.mjs`:

| Functie | Wat hij keurt of doet | Vindplaats |
|---|---|---|
| `Fout` | fout met `code`, tekst en optioneel `extra` (vaste velden voor een scherm) | `hulp.mjs:4` |
| `eis(ok, code, tekst)` | gooit een `Fout` als `ok` niet waar is | `hulp.mjs:5` |
| `isDatum` | tekst `JJJJ-MM-DD`, alleen de jaren 2000 tot en met 2099 en een bestaande datum | `hulp.mjs:7-8` |
| `isId` | geheel getal groter dan 0 en hooguit 2147483647 | `hulp.mjs:9` |
| `tekst(x, max = 200)` | niet-lege tekst van hooguit `max` tekens | `hulp.mjs:10` |
| `mag(ik, permissie)` | staat de permissie in `ik.permissies` | `hulp.mjs:11` |
| `isEmail` | één e-mailadres, hooguit 200 tekens | `hulp.mjs:36` |
| `isEmails` | een tot vijf adressen met komma's, samen hooguit 600 tekens | `hulp.mjs:38` |

- **Regels:** het bestand doet geen I/O behalve via de meegegeven client (`hulp.mjs:1`). `server.mjs` exporteert `Fout`, `eis`, `isDatum`, `isId`, `tekst`, `mag` en `audit` opnieuw (`server.mjs:221`).
- **Gegevens:** geen.
- **Toets:** indirect in `toets.mjs:263-270` (datum en id buiten het bereik).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `hulp.mjs` | `hulp.mjs:1-38` |
