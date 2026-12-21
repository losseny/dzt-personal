# KLA-38 Laatste mailcontact voor Opvolgen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per klant de tijd van het laatste mailcontact, in of uit, voor "dagen stil" in Opvolgen. Mail van een automaat of uit Updates, Reclame of Sociaal telt niet.
- **Stand in v1:** aan, zonder flag; geen route (`klanten/routes.mjs:207-215`, `klanten/routes.mjs:237`). `[gecontroleerd]`.
- **Wie:** `mail.gebruiken` en een grant op een mailbox (`klanten/routes.mjs:208`, `klanten/routes.mjs:125`).
- **Schermen:** geen eigen scherm; Opvolgen gebruikt het (`server.mjs:592`).
- **Routes, functie of taak:** `laatsteMail` (`klanten/routes.mjs:207`).
- **Regels:** dezelfde bron en rechten als het laatste contact in het overzicht (`klanten/routes.mjs:203`); zonder automaten: afzenders als noreply, notifications, nieuwsbrief, mailer-daemon, postmaster of bounce en de Gmail-categorieën Updates, Promotions en Social (`klanten/routes.mjs:45-47`, `klanten/routes.mjs:210`); alleen de tijd, geen adres (`klanten/routes.mjs:203`, `klanten/routes.mjs:213`).
- **Gegevens:** zoals KLA-03 (mail).
- **Toets:** `klanten/toets.mjs:310`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laatsteMail`, `GEEN_AUTOMAAT` | `klanten/routes.mjs:207`, `klanten/routes.mjs:46` |
