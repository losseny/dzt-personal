# MLK-53 De handtekening uit Gmail

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het starten en daarna dagelijks leest de server de standaard-handtekening van de eigenaar uit Gmail en zet die als standaardhandtekening van zijn eigen mailbox in DZT Mail. Een wijziging in Instellingen wordt bij de volgende ronde weer die uit Gmail.
- **Stand in v1:** aan, niet als `UREN_PG` gezet is (`server.mjs:2261-2262`); alleen met een gekoppelde Gmail (`gmail.mjs:51`). `[gecontroleerd]`.
- **Wie:** de server, alleen voor het account `EIGENAAR` (`server.mjs:2265`); handmatig met `npm run handtekening` of `npm run mail -- handtekening droog` (`scripts/mail.mjs:83-95`).
- **Schermen:** geen; het resultaat staat in de instellingen bij de handtekening (`app.js:4399`).
- **Routes, functie of taak:** taak `handtekening`, 20 s na de start en elke `24 * 3600e3` ms (`server.mjs:2264-2271`); `synchroniseerHandtekening` (`gmail.mjs:50-82`); `handtekeningUitGmail` (`gmail.mjs:234-239`).
- **Regels:** de handtekening van het primaire adres, anders van het standaardadres (`gmail.mjs:237`). Meer dan 20 000 tekens geeft `te_groot` (`gmail.mjs:54`). De platte tekst wordt afgeleid en hooguit 5000 tekens (`gmail.mjs:55`). Alleen bij een mailbox van het eigen adres met de rol `editor` (`gmail.mjs:58-61`). Bestaat er een standaard, dan wordt die bijgewerkt met revision plus één; anders een nieuwe rij; gelijk gebleven schrijft niets (`gmail.mjs:65-77`). Audit `signature.gmail_sync` (`gmail.mjs:78`). Droog leest alleen (`gmail.mjs:57`). In het log alleen de status, behalve `gelijk` en `niet_gekoppeld` (`server.mjs:2267`).
- **Gegevens:** schrijft `mail_signatures`, `audit_events`; leest `app_users`, `gebruiker`, `mailbox_grants`, `mailboxes`.
- **Toets:** `mail/toets.mjs:3418-3426`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Taak `handtekening`, `synchroniseerHandtekening`, `handtekeningUitGmail` | `server.mjs:2264`, `gmail.mjs:50`, `gmail.mjs:234` |
