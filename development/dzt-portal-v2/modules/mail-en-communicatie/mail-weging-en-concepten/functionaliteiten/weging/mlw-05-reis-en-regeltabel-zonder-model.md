# MLW-05 Reisbevestiging en regeltabel: wegen zonder model

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gesprek dat eruitziet als een reisbevestiging gaat nooit naar het model en krijgt info en privé. Een gesprek waarop een regel uit de regeltabel past, krijgt (als de regel aan staat) de weging van die regel zonder model.
- **Stand in v1:** aan binnen de weegronde (achter `mail.weging`). De regel per regel: aan of schaduw (`mail/weging.mjs:416-427`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de regels zet de beheerder van de regeltabel (module mail-kern).
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `weegRonde` (`mail/weging.mjs:410-427`, `mail/weging.mjs:455-457`); `lijktReis` uit `dag/reis.mjs` (`mail/weging.mjs:414`); `leesRegels`, `eersteRegel`, `wegingVanRegel` uit `mail/regeltabel.mjs` (`mail/weging.mjs:27`, `mail/weging.mjs:418-426`).
- **Regels:** reis: op het onderwerp en de hele tekst van het nieuwste en de eerdere berichten; weging info, privé, reden "Reisbevestiging: privé, niet gewogen" (`mail/weging.mjs:415`, `mail/weging.mjs:455-456`). Regeltabel: niet bij reis; de eerste passende regel; elke treffer wordt vastgelegd per regel, gesprek en versie; alleen `stand = 'aan'` geeft een weging zonder model, schaduw legt alleen de treffer vast (`mail/weging.mjs:419-427`). Het commentaar noemt de vorm die de drie lezers kennen als grens (`mail/weging.mjs:413`).
- **Gegevens:** schrijft `mail_regel_treffer`, `mail_weging` (met `regel_id`, `mail/weging.mjs:483`); leest `mail_regel` via `leesRegels`.
- **Toets:** `mail/toets.mjs:2974` (reismail); `mail/toets.mjs:3440` (regeltabel).
- **Zekerheid:** `[gecontroleerd]` voor wat in `mail/weging.mjs` staat; `lijktReis` en `mail/regeltabel.mjs` zijn hier niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Reis en regeltabel in `weegRonde` | `mail/weging.mjs:410`, `mail/weging.mjs:416` |
| `lijktReis`, `eersteRegel`, `wegingVanRegel` | `dag/reis.mjs`, `mail/regeltabel.mjs` |
