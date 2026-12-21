# PAY-12 Vanzelf als concept in Gmail op de 17e om 09:00

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de 17e vanaf 09:00 (in het weekend de maandag erna) zet de server de payrollvoorstellen van die verloningsmaand die nog
  alleen in Command staan als concept in de Gmail van de eigenaar. Elk voorstel krijgt één poging. Versturen blijft zijn klik.
- **Stand in v1:** achter de flag `payroll.gmail.auto`, beginwaarde true (`migraties/1541-payroll-gmail.sql:11-13`,
  `payroll/payroll.mjs:223`, `payroll/payroll.mjs:243`). `[gecontroleerd]`; de stand in productie is `[onbekend]`.
- **Wie:** de server, namens de eigenaar van het concept (`payroll/payroll.mjs:263`, `payroll/payroll.mjs:269`).
- **Schermen:** geen scherm; het resultaat is een concept in Gmail en een stand in `gmail_auto`.
- **Routes, functie of taak:** de taak `payroll`, na `payrollRonde` (`server.mjs:2036-2038`); functies `naarGmail`
  (`payroll/payroll.mjs:242-277`) en `gmailDag` (`payroll/payroll.mjs:225-229`); de echte zet is `zetInGmail` van DZT Mail
  (`payroll/payroll.mjs:242`).
- **Regels:**
  - Flag niet aan: `uit` (`payroll/payroll.mjs:243`).
  - Voor de dag van `gmailDag` of op die dag voor 09:00 Amsterdam: `wacht` (`payroll/payroll.mjs:247-248`). Een zaterdag de 17e wordt
    de 19e, een zondag de 18e (`payroll/payroll.mjs:226-227`). Feestdagen worden niet bekeken (`payroll/payroll.mjs:225-229`).
  - Eerst krijgen alle voorstellen van die maand met een `draft_id` en een lege `gmail_auto` de stand `bezig`; wat eenmaal `bezig` werd,
    komt nooit opnieuw, ook niet na een herstart (`payroll/payroll.mjs:249-253`).
  - Per voorstel: concept weg, niet meer `draft` of geen `voorstel = 'payroll'` geeft `weg`; niet meer `local_only` geeft `al_in_gmail`;
    anders de waarschuwing van PAY-13 en `zetInGmail` (`payroll/payroll.mjs:263-270`).
  - De uitkomst is `ok`, de foutcode van `zetInGmail`, `adres_tweeling` of bij een andere uitzondering `gmail_fout`; die gaat in
    `gmail_auto` (`payroll/payroll.mjs:269-274`).
  - Migratie 1541 zette alle bestaande rijen op `voor_regel`, zodat november en december niet vanzelf gingen
    (`migraties/1541-payroll-gmail.sql:8-9`).
  - `zetInGmail` laat per concept maar één aanroep tegelijk toe (`mail/naar-gmail.mjs:71-76`).
- **Gegevens:** leest en schrijft `payroll_maand`, `payroll_overzicht` (`gmail_auto`, `gmail_auto_op`), `mail_drafts`; leest
  `feature_flag`, `app_users`, `gebruiker`.
- **Toets:** `payroll/toets-gmail.mjs` (niet voor 09:00, weekend, één poging ook na een fout, `al_in_gmail`, de flag uit).
- **Zekerheid:** `[gecontroleerd]`; `zetInGmail` is gelezen tot regel 100.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naarGmail`, `gmailDag`, `GMAIL_AUTO` | `payroll/payroll.mjs:242`, `payroll/payroll.mjs:225`, `payroll/payroll.mjs:223` |
| De aanroep in de taak | `server.mjs:2036-2038` |
| `zetInGmail` | `mail/naar-gmail.mjs:72` |
