# MLW-39 Adrescontrole bij concepten

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per ontvanger zegt een regel (geen AI) of het adres bekend, intern, nieuw of een tweeling van een bekend adres is. Een tweeling (hetzelfde lokale deel zonder punten of +tag op hetzelfde domein) wordt geweigerd bij Zet in Gmail en bij Verstuur; een nieuw adres is een waarschuwing. Voor het agent-account wordt ook een nieuw adres geweigerd.
- **Stand in v1:** aan (`mail/adrescheck.mjs:22-69`). `[gecontroleerd]`.
- **Wie:** geen eigen recht; geldt voor iedereen die een concept zet of verstuurt.
- **Schermen:** de kaart in de stapel toont het veld `adres` (`mail/stapel.mjs:149`, `mail/stapel.mjs:294`); de bevestiging van Verstuur toont een nieuw adres (`CLAUDE.md:440`) `[alleen documentatie]`.
- **Routes, functie of taak:** `keurAdressen` (`mail/adrescheck.mjs:22-35`), `bekendeAdressen` (`mail/adrescheck.mjs:38-46`), `keurMetDb` (`mail/adrescheck.mjs:48`), `weigerTweeling` (`mail/adrescheck.mjs:61-69`, gebruikt in `gmail.mjs:22`), `weigerNieuw` (`mail/adrescheck.mjs:54-58`, gebruikt in `mail/routes.mjs:864-865`); in Verstuur (`mail/verstuur.mjs:80-83`) en in de stapel (`mail/stapel.mjs:139`, `mail/stapel.mjs:281`).
- **Regels:** bekend: ooit afzender in `mail_messages` of een contactpersoon in `klant_contact`, hoofdletters tellen niet (`mail/adrescheck.mjs:38-46`); intern: het eigen domein (`mail/adrescheck.mjs:15`, `mail/adrescheck.mjs:29`); tweeling: niet bekend maar een bekend adres op hetzelfde domein met dezelfde kern zonder punten en zonder +tag; op gmail.com en googlemail.com telt dat als bekend (`mail/adrescheck.mjs:16-19`, `mail/adrescheck.mjs:31-32`); nieuw: de rest (`mail/adrescheck.mjs:33`). De query vraagt alleen de betrokken externe domeinen (`mail/adrescheck.mjs:39-40`). Fout 409 met code `adres_tweeling` en het voorstel, of `adres_nieuw` zonder adres in de tekst (`mail/adrescheck.mjs:54-69`). In log en audit nooit een adres (`mail/adrescheck.mjs:11`).
- **Gegevens:** leest `mail_messages`, `klant_contact`.
- **Toets:** `mail/toets-adrescheck.mjs:1-43` (in de keten, `package.json:18`).
- **Zekerheid:** `[gecontroleerd]`. Het commentaar en de toets noemen een echt adrespaar als voorbeeld (`mail/adrescheck.mjs:4`, `mail/toets-adrescheck.mjs:5-21`; namen niet overgenomen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurAdressen`, `bekendeAdressen`, `weigerTweeling`, `weigerNieuw` | `mail/adrescheck.mjs:22`, `mail/adrescheck.mjs:38`, `mail/adrescheck.mjs:61`, `mail/adrescheck.mjs:54` |
