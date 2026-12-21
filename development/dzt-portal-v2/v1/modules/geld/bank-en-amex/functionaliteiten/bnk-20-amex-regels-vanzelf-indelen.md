# BNK-20 AMEX-regels vanzelf indelen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** regels die nog geen soort hebben, deelt het portaal zelf in met vaste regels, in een vaste volgorde. Een regel, geen AI. Wat de eigenaar zelf zette, wordt nooit overschreven.
- **Stand in v1:** aan (`amex/amex.mjs:112-151`).
- **Wie:** geen eigen recht; loopt mee met het inlezen, het koppelen, het indelen met onthouden en de automaat.
- **Schermen:** geen eigen scherm; op AMEX toont de titel van de soort waar hij vandaan komt (`sales/schermen.js:1120`, `sales/schermen.js:1165`).
- **Routes, functie of taak:** `deelIn` (`amex/amex.mjs:112`), `betaalbewijsProject` (`amex/amex.mjs:161`), `agendaProjecten` (`amex/amex.mjs:194`), `zakelijkeAgenda` (`amex/amex.mjs:173`), `collegaVan` (`amex/amex.mjs:26`). Aangeroepen in `POST /api/amexinvoer` (`ritten.mjs:410`), `POST /api/amexkoppel` (`ritten.mjs:432`), `POST /api/amexindelen` (`amex/amex.mjs:426`) en de taak `amex-voorstel` (`server.mjs:2023`).
- **Regels:**
  1. Gekoppeld aan een rit of bon: zakelijk met dat project, bron `rit`. Wijzen rit en bon naar verschillende projecten, dan zakelijk zonder project (`amex/amex.mjs:113-117`).
  2. De onthouden regel van de tegenpartij: soort, btw, land, project uit de regel en de categorie als die nog leeg is, bron `regel` (`amex/amex.mjs:118`, `amex/amex.mjs:121-124`).
  3. Hotel of Booking (`BOEKING`, `amex/amex.mjs:154`): alleen via het betaalbewijs, bron `reis`. Kandidaten zijn een boeking uit een betaalbewijs (`reis_boeking`, datum van de mail) en een AMEX-bon zonder koppeling, met precies hetzelfde bedrag en hooguit drie dagen ernaast; alleen bij precies één kandidaat (`amex/amex.mjs:125-129`, `amex/amex.mjs:161-167`). Nooit via uren of agenda.
  4. Een reisachtige afschrijving (`REISACHTIG`, `amex/amex.mjs:17`) die niet van een collega is: schreef de eigenaar die dag uren op precies één project dat niet intern is, dan dat project, bron `klantdag`; schreef hij geen uren en geeft de agenda een project, bron `agenda` (`amex/amex.mjs:130-135`).
  5. Een eerdere keuze: dezelfde tegenpartij is minstens twee keer met de hand ingedeeld en altijd hetzelfde; het project alleen als dat ook steeds hetzelfde was, bron `eerder` (`amex/amex.mjs:137-149`).
  - Het project uit de agenda (`agendaProjecten`): valt de dag in een reis van de eigenaar, dan het project van die reis, alleen als alle reizen die dag hetzelfde project hebben (`amex/amex.mjs:201-211`). Anders zijn agenda in stukken van hooguit 31 dagen, alleen zakelijke items (`zakelijkVoorChief`); precies één afspraak die `projectVoorstellen` zeker aan een project koppelt; de klant is niet het eigen bedrijf (`EIGEN`) (`amex/amex.mjs:170`, `amex/amex.mjs:173-186`, `amex/amex.mjs:212-222`). Leest de agenda niet of is het e-mailadres anders, dan alleen de reizen (`amex/amex.mjs:181`, `amex/amex.mjs:213`).
  - Een collega met de kaart (`COLLEGA`): tegenpartijen die tot en met een einddatum nooit een project uit de uren of agenda van de eigenaar krijgen (`amex/amex.mjs:19-26`, namen niet overgenomen). De einddatum in de code is 1 december 2026 (`amex/amex.mjs:25`).
  - Elke UPDATE heeft `soort IS NULL` als voorwaarde (`amex/amex.mjs:117`, `amex/amex.mjs:123`, `amex/amex.mjs:129`, `amex/amex.mjs:133-134`, `amex/amex.mjs:148`).
  - Bij het koppelen in Ritten wordt `deelIn` zonder eigenaar aangeroepen; dan vallen regel 4 en de agenda weg (`ritten.mjs:432`, `amex/amex.mjs:130`).
- **Gegevens:** leest en schrijft `amex_transactie`; leest `rit`, `declaratie`, `geld_regel`, `reis_boeking`, `mail_messages`, `reis`, `uur`, `gebruiker`, `project`, `klant`.
- **Toets:** `amex/toets.mjs:132-133`, `amex/toets.mjs:249-258`.
- **Zekerheid:** `[gecontroleerd]`. `zakelijkVoorChief` en `projectVoorstellen` zijn niet gelezen (modules Kantoor en Uren).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `deelIn` | `amex/amex.mjs:112` |
| `REISACHTIG`, `COLLEGA`, `BOEKING`, `EIGEN` | `amex/amex.mjs:17`, `amex/amex.mjs:25`, `amex/amex.mjs:154`, `amex/amex.mjs:170` |
| `betaalbewijsProject`, `agendaProjecten`, `zakelijkeAgenda` | `amex/amex.mjs:161`, `amex/amex.mjs:194`, `amex/amex.mjs:173` |
