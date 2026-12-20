# SRV-19 De mutatielaag: transactie en idempotentiebon

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk wijzigend verzoek via de router loopt in één transactie. Een POST moet een `Idempotency-Key` hebben; de server bewaart per sleutel een bon met het antwoord en geeft bij een herhaling dat eerste antwoord terug.
- **Stand in v1:** aan.
- **Wie:** elk wijzigend verzoek via de routetabel. Niet: DZT Mail onder `/api/v1/` en de ingangen van SRV-15 en SRV-24.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `muteer(req, pad, ruw, voerUit, ik)` (`server.mjs:1134-1170`), `ZONDER_BON` (`server.mjs:1116`).
- **Regels:**
  - Een POST zonder sleutel geeft 428, behalve op een pad zonder bon (`server.mjs:1140`). De sleutel moet de vorm van een UUID hebben, anders 400 (`server.mjs:1141`). PUT en DELETE mogen zonder sleutel.
  - Geen bon voor de paden in `ZONDER_BON` (twintig paden, `server.mjs:1116`) en voor `/api/leren/:id/vraag`, `/api/learning/:id/vraag`, `/api/projectdocrij/:id/wachtwoord`, `/api/klanttoegang/:id/uitnodiging` en `/uitnodigingmail` en alles onder `/api/hr` en `/api/hritem` (`server.mjs:1137`). Op die paden wordt de kop `Idempotency-Key` genegeerd (`server.mjs:1138`).
  - De kop `x-dzt-als` moet gelijk zijn aan het id van de aangemelde gebruiker, anders 409 (`server.mjs:1142-1145`).
  - De hash van de bon is sha256 over methode, pad met zoekdeel en de ruwe body (`server.mjs:1146`).
  - In de transactie zet de server `dzt.ik` op het id van de gebruiker (`server.mjs:1152`); de triggers van de inbox lezen dat (`migraties/1080-inbox.sql:20-21`).
  - Bestaat de sleutel al: terugdraaien en het bewaarde antwoord geven, alleen als actor en hash gelijk zijn en er een antwoord is; anders 409 (`server.mjs:1155-1162`).
  - Na de route wordt het antwoord als JSON in de bon gezet; bij een antwoord met `bestand` alleen `{ ok: true }` (`server.mjs:1164-1166`).
  - Elke fout draait de transactie terug; er blijft dan geen bon (`server.mjs:1169`).
  - De audit schrijft elke route zelf met `audit(c, ...)` in dezelfde transactie (`hulp.mjs:17-20`).
  - Bonnen ouder dan 90 dagen wist de taak `opruimen` (`achtergrond.mjs:271`, module achtergrond-en-ai).
- **Gegevens:** schrijft en leest `command_receipt`.
- **Toets:** `toets.mjs:288-306` (zelfde sleutel, andere inhoud, andere actor, drie tegelijk, geen bon na een fout, geen UUID, 428), `toets.mjs:437-443` (audit in dezelfde transactie), `urenapp/toets.mjs:815` (`x-dzt-als`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `muteer` | `server.mjs:1134` |
| `ZONDER_BON` | `server.mjs:1116` |
| Tabel `command_receipt` | `migraties/004-audit-en-idempotentie.sql:21` |
| Opruimen van bonnen | `achtergrond.mjs:271` |
