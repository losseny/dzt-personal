# KPO-45 De SMTP-relay en het beheerscript

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één mail via de Google Workspace SMTP-relay, met de hand gebouwd op `node:net` en `node:tls`: STARTTLS verplicht, certificaat en hostnaam gecontroleerd, AUTH PLAIN of LOGIN, één ontvanger, tekst en HTML, optioneel bijlagen. Een script zet het relay-account, stuurt een proefmail, toont de stand en zet de flag `klantlogin.mail`.
- **Stand in v1:** aan; zonder het geheim `smtp-relay` met een afzender op het eigen domein geeft de relay `mislukt` (`server.mjs:1759-1764`).
- **Wie:** geen gebruiker; het script draait de eigenaar in een PowerShell (`scripts/klantmail.mjs:1-5`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `stuurViaRelay` en `bouwBericht` (`klantportaal/smtp.mjs:50-122`); `klantRelay` (`server.mjs:1760-1764`); `scripts/klantmail.mjs` met `relay`, `proef`, `stand`, `aan` en `uit` (`scripts/klantmail.mjs:1-5`).
- **Regels:** relay `smtp-relay.gmail.com` poort 587 (`klantportaal/smtp.mjs:13`). Een adres zonder spatie, `<`, `>`, komma of regeleinde; een IDN-domein wordt punycode (`klantportaal/smtp.mjs:14-15`, `klantportaal/smtp.mjs:77-78`). Zonder STARTTLS gaat er geen AUTH de lijn op; minstens TLS 1.2 (`klantportaal/smtp.mjs:75`, `klantportaal/smtp.mjs:94-100`). Uitkomst `geaccepteerd`, `mislukt` of `onbekend` (na de punt geen antwoord): nooit opnieuw (`klantportaal/smtp.mjs:5-6`, `klantportaal/smtp.mjs:112-120`). In de reden alleen de SMTP-code en een vaste stapnaam (`klantportaal/smtp.mjs:85-90`). Kopregels `Auto-Submitted` en `X-Auto-Response-Suppress` (`klantportaal/smtp.mjs:53-54`). Bijlagen: PDF, JPEG of PNG (`klantportaal/smtp.mjs:58-66`). Het geheim leest de server pas bij het versturen (`server.mjs:1759`).
- **Gegevens:** geen tabel.
- **Toets:** `klantportaal/toets-klantmail.mjs:14`, `:17`, `:32`.
- **Zekerheid:** `[gecontroleerd]`; de rest van `scripts/klantmail.mjs` na regel 15 niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stuurViaRelay`, `bouwBericht`, `RELAY`, `isAdres` | `klantportaal/smtp.mjs:74`, `:50`, `:13`, `:15` |
| `klantRelay` | `server.mjs:1760` |
