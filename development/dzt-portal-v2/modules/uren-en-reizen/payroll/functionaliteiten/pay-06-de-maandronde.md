# PAY-06 De maandronde maakt de voorstellen

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur kijkt de server of er voor de lopende verloningsmaand al voorstellen zijn. Zo niet, dan maakt hij eerst per
  medewerker het voorstel met zijn eigen overzicht en daarna het voorstel aan het salarisbureau, elk met een PDF.
- **Stand in v1:** aan; de taak heeft geen flag (`server.mjs:2033-2040`, `payroll/payroll.mjs:161-213`).
- **Wie:** de server, namens de eigenaar (`server.mjs:2034`).
- **Schermen:** geen scherm; het resultaat zijn voorstellen in Command (PAY-10).
- **Routes, functie of taak:** de taak `payroll` (`server.mjs:2033`); functie `payrollRonde` (`payroll/payroll.mjs:161-213`); hulpfunctie
  `voorstel` (`payroll/payroll.mjs:151-157`).
- **Regels:**
  - Geen maand (vóór de start): `niets` (`payroll/payroll.mjs:162-163`).
  - Heeft `payroll_maand` voor die maand al een `draft_id`, dan doet de ronde niets meer (`payroll/payroll.mjs:164`).
  - De afzender is de gebruiker van de eigenaar met een editor-recht op de mailbox met het adres van de eigenaar; anders `geen_mailbox`
    (`payroll/payroll.mjs:165-167`).
  - Per medewerker eerst zijn eigen voorstel. Heeft `payroll_overzicht` al een `draft_id`, dan wordt dat voorstel overgeslagen
    (`payroll/payroll.mjs:185-189`). Zonder voorstel wordt de PDF elke poging vers gemaakt en overschreven zolang er geen `draft_id`
    is (`payroll/payroll.mjs:190-197`).
  - Daarna het voorstel aan het salarisbureau; ook die PDF wordt overschreven zolang er geen `draft_id` is
    (`payroll/payroll.mjs:203-206`).
  - Een voorstel is een nieuw concept in DZT Mail (`concepten.maak` en `concepten.bewaar`) met een vaste ontvanger, onderwerp, tekst
    en een verwijzing naar de PDF als bijlage; daarna zet de ronde `bron = 'ai'` en `voorstel = 'payroll'` op het concept
    (`payroll/payroll.mjs:151-156`).
  - De idempotentiesleutels zijn `payroll-<maand>-<gebruiker-id>` en `payroll-<maand>-vcsw`, met `-tekst` voor het bewaren
    (`payroll/payroll.mjs:154`, `payroll/payroll.mjs:198`, `payroll/payroll.mjs:209`). DZT Mail eist minstens 16 tekens
    (`mail/domain.mjs:40`); het commentaar noemt dat de oude sleutel `payroll-2026-11` er 15 had en het voorstel er vanaf
    20 november 2026 daardoor niet kwam (`payroll/payroll.mjs:207-208`).
  - Na het voorstel slaat de ronde de `draft_id` op (`payroll/payroll.mjs:200`, `payroll/payroll.mjs:211`).
  - Uitkomst: `voorstel` (`payroll/payroll.mjs:212`); zie PAY-14.
- **Gegevens:** leest `payroll_maand`, `payroll_overzicht`, `app_users`, `mailbox_grants`, `mailboxes`, `gebruiker`, `uur`, `taak`,
  `project`, `rit`, `rit_tarief`, `declaratie`; schrijft `payroll_overzicht`, `payroll_maand`, `mail_drafts`.
- **Toets:** `payroll/payroll.mjs:346-366` (alle sleutels door de echte keuring van `once`; een voorstel dat er al staat komt niet
  opnieuw); `declaraties/toets.mjs:169`.
- **Zekerheid:** `[gecontroleerd]` voor `payroll/payroll.mjs`; wat `concepten.maak` en `concepten.bewaar` verder doen, is niet gelezen
  `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `payrollRonde` | `payroll/payroll.mjs:161` |
| `voorstel` | `payroll/payroll.mjs:151` |
| De taak `payroll` | `server.mjs:2033-2040` |
| `maakConcepten`, `bewaar` | `mail/concepten.mjs:163`, `mail/concepten.mjs:274` |
| `once` | `mail/domain.mjs:39` |
