# MLN-13 Werk project bij: een voorstel voor het projectlog vragen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op zijn klik leest het model de laatste berichten van een gekoppeld zakelijk gesprek en stelt één regel voor het projectlog voor (update, besluit, risico of klantcontact). Er wordt nog niets in het log geschreven.
- **Stand in v1:** aan, zonder flag of beleid (`mail/projectvoorstel.mjs:47-62`, `mail/routes.mjs:701-705`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`mail/routes.mjs:702`) en alleen als editor van de mailbox (`mail/projectvoorstel.mjs:39`).
- **Schermen:** het losse mailvenster, knop Werk project bij bij een gekoppeld gesprek (`mailclient/scherm.js:124-127`); de open voorstellen komen mee in het gespreksblad (`mail/routes.mjs:699`, `mail/projectvoorstel.mjs:65-68`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/projectvoorstel` (`mail/routes.mjs:701-705`); `maakVoorstel` (`mail/projectvoorstel.mjs:47-62`); `openVoorstellen` (`mail/projectvoorstel.mjs:65-68`); `keurVoorstel` (`mail/projectvoorstel.mjs:17-25`).
- **Regels:**
  - Het gesprek moet gekoppeld zijn, aan een project met klant, met hem als editor; anders 404 (`mail/projectvoorstel.mjs:36-42`). Niet zakelijk (weging niet `prive = false`, bak `spam` of privé volgens `lijktPrive`): 409 (`mail/projectvoorstel.mjs:43`).
  - Hooguit 20 voorstellen per persoon per dag, anders 429 (`mail/projectvoorstel.mjs:10`, `mail/projectvoorstel.mjs:49-50`).
  - De laatste zes berichten (inkomend of uitgaand, geen spam, prullenbak of concept), elk hooguit 4000 tekens platte tekst; geen berichten = 409 (`mail/projectvoorstel.mjs:11-12`, `mail/projectvoorstel.mjs:51-55`).
  - Het model is `sonnet` met een time-out van 120 seconden, zonder gereedschap; in de route het conceptmodel als dat is meegegeven (`mail/projectvoorstel.mjs:47`, `mail/routes.mjs:703`). Een fout: 503; een onbruikbaar antwoord: 502 (`mail/projectvoorstel.mjs:57-58`).
  - Keuring: één JSON-object met een soort uit de vier en een tekst van 5 tot 1200 tekens (`mail/projectvoorstel.mjs:9`, `mail/projectvoorstel.mjs:17-25`).
  - Het voorstel komt in `mail_projectvoorstel` met stand `open` (`mail/projectvoorstel.mjs:60`, `migraties/1358-mail-projectlog.sql:25`). Het gespreksblad toont hooguit vijf open voorstellen van hem (`mail/projectvoorstel.mjs:66`).
- **Gegevens:** schrijft `mail_projectvoorstel`; leest `mail_threads`, `mail_thread_projects`, `project`, `klant`, `mailbox_grants`, `mail_weging`, `mail_messages`.
- **Toets:** `mail/toets.mjs:3692-3707` (alleen de eigenaar, open voorstel in het gespreksblad, onbruikbaar antwoord, privé).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakVoorstel`, `gesprek`, `prompt`, `keurVoorstel` | `mail/projectvoorstel.mjs:47`, `mail/projectvoorstel.mjs:36`, `mail/projectvoorstel.mjs:27`, `mail/projectvoorstel.mjs:17` |
| De route | `mail/routes.mjs:701` |
