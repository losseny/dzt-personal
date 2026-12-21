# KNS-05 Een veld van een kans wijzigen in het bord

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met één tik in een cel van het bord, de Pijplijn (Bijwerken) of de kanban de fase, de waarde, de kans in procenten of de verwachte sluiting van een kans wijzigen.
- **Stand in v1:** aan (achter `salesapp`). Het commentaar zegt dat de fase via Opvolgen gaat; de code schrijft de fase zelf via `wijzigKans` (zie [verschillen](../../verschillen-documentatie-en-code.md)). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`salesapp/routes.mjs:82`); met `sales.gebruiken` 403.
- **Schermen:** Bord (cellen en fasechip, `salesapp/salesapp.js:77-98`, `salesapp/salesapp.js:189-192`), Kanban (KNS-06), Pijplijn › Bijwerken (KNS-03).
- **Routes, functie of taak:** `POST /api/salesappdeal { opdracht, deal, veld, waarde, van }` (`salesapp/routes.mjs:80-134`); het deel `veld: status|waarde|kans|sluiting` (`salesapp/routes.mjs:128-133`). De velden `concept` en `aivoorstel` van dezelfde route staan in KNS-29 en KNS-11.
- **Regels:** `opdracht` is een uuid per handeling (`salesapp/routes.mjs:83`); `deal` het interne id als tekst (`salesapp/routes.mjs:85`). `keurVeld` keurt: fase een van de zes, waarde met de parser van `salesdb/kansen.mjs`, kans een heel getal 0 tot 100, sluiting een echte dag (`salesapp/bord.mjs:78-94`). Twee verzoeken op dezelfde kans lopen na elkaar via `pg_advisory_xact_lock(2930, deal)` (`salesapp/routes.mjs:90`). Dezelfde opdracht nog eens geeft `al: true`, herkend aan `audit_event.details.opdracht` (`salesapp/routes.mjs:92-93`). `van` is wat het scherm zag; staat de kans intussen anders, dan 409 en niets geschreven (`salesapp/routes.mjs:130-131`, `salesdb/kansen.mjs:172`). De waarde gaat als centen naar `wijzigKans` (`salesapp/routes.mjs:129-131`). Audit `deal.<veld>` met alleen de opdracht (`salesapp/routes.mjs:132`), naast `deal.gewijzigd` van `wijzigKans` (`salesdb/kansen.mjs:191`). Na schrijven vervaagt de rij en leest de schil opnieuw (`salesapp/salesapp.js:64-74`).
- **Gegevens:** schrijft `deal`, `deal_historie`, `audit_event`; leest `audit_event`.
- **Toets:** `salesapp/toets.mjs:247` (409), `salesapp/toets.mjs:250` (fase zonder de schakelaar van Opvolgen), `salesdb/toets-kansen.mjs:109`.
- **Zekerheid:** `[gecontroleerd]`. Of de advisory lock werkt hangt af van of `c` een transactie is; dat is niet nagegaan in de router `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/salesappdeal'`, `keurVeld` | `salesapp/routes.mjs:80`, `salesapp/bord.mjs:78` |
| `zet`, `celInvoer`, `faseChip` | `salesapp/salesapp.js:64`, `salesapp/salesapp.js:77`, `salesapp/salesapp.js:90` |
