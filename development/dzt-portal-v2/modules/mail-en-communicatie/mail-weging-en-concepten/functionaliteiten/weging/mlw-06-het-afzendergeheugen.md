# MLW-06 Het afzendergeheugen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** kregen de laatste vier modelwegingen van een afzender steeds dezelfde bak zonder iets te doen en veranderde niemand die bak met de hand, dan geeft een regel die bak zonder model. Eerst alleen gemeten naast het model.
- **Stand in v1:** meten achter de flag `mail.afzender` (beginwaarde true, `migraties/1577-mail-zuinig.sql:33`; `mail/weging.mjs:431`). Wegen zonder model achter `mail.afzender.live` (beginwaarde false, `migraties/1577-mail-zuinig.sql:34`; `mail/weging.mjs:437`). Beide binnen de weegronde, dus ook achter `mail.weging`. `[gecontroleerd]`.
- **Wie:** geen gebruiker. Het commentaar van de migratie zegt dat live alleen op het Ja van de eigenaar aan gaat (`migraties/1577-mail-zuinig.sql:14-15`) `[alleen documentatie]`.
- **Schermen:** geen eigen scherm. `CLAUDE.md:3929-3931` noemt een telling onder Meer › Mailregels `[alleen documentatie]`.
- **Routes, functie of taak:** `afzenderBak` (`mail/weging.mjs:321-332`), `wegingVanAfzender` (`mail/weging.mjs:335-336`), in `weegRonde` (`mail/weging.mjs:428-438`, `mail/weging.mjs:458-466`).
- **Regels:** `AFZENDER_MIN` = 4 eerdere wegingen van hetzelfde adres in andere gesprekken, zonder keuring `regel` of `afzender` (`mail/weging.mjs:321`, `mail/weging.mjs:324-326`); alle vier keuring ok, geen spam, dezelfde bak, niet privé, niet urgent, geen vraag, geen werkitem, soort leeg of ter-info (`mail/weging.mjs:327-328`); geen gesprek van dat adres waarvan de mens een andere bak koos (`mail/weging.mjs:329-331`). Niet bij reis, een regeltreffer, een gesprek waarin de mens de bak koos of hij schreef, eerdere niet gewogen berichten, vergeten mail of de vaste privétoets (`mail/weging.mjs:431-433`). De weging zonder model: geen werk, niet urgent, niet privé, keuring `afzender` (`mail/weging.mjs:335-336`). Schaduw: na het model een rij met de bak van de regel, de bak van het model en of het model werk zag; geen rij als het model faalde (`mail/weging.mjs:459-466`).
- **Gegevens:** leest `mail_weging` (kolom `van`, `migraties/1577-mail-zuinig.sql:16`), `mail_werkitem`, `mail_bak`; schrijft `mail_afzender_schaduw` (`migraties/1577-mail-zuinig.sql:22-30`).
- **Toets:** `mail/toets.mjs:3521` (afzendergeheugen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `afzenderBak`, `wegingVanAfzender`, de schaduwmeting | `mail/weging.mjs:322`, `mail/weging.mjs:335`, `mail/weging.mjs:461` |
