# NOT-25 Push na verwerking

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het verwerken van een notitie krijgt de eigenaar één pushmelding op zijn eigen toestellen met alleen aantallen, bijvoorbeeld hoeveel mailvoorstellen, todo's, stappen om te kiezen en open vragen. Een tik opent de klant of de notitie in Command.
- **Stand in v1:** achter de vlag `cc.push.dossier` (beginwaarde `true`, `migraties/1007-klantdossier.sql:41`); alleen met VAPID-sleutels (`notitie-dossier.mjs:240`, `server.mjs:2329`).
- **Wie:** de toestellen van de eigenaar, niet die van de Uren-app (`NOT d.uren`, `notitie-dossier.mjs:241-242`).
- **Schermen:** pushmelding "Klantdossier bijgewerkt" (`notitie-dossier.mjs:244`).
- **Routes, functie of taak:** binnen `dossierRonde` (`notitie-dossier.mjs:239-249`); `pushTekst` (`notitie-dossier.mjs:140-145`); `stuurPush` en `werkStil` (`push.mjs:70`, `push.mjs:107`).
- **Regels:** geen push bij een fout of zonder iets te melden (`notitie-dossier.mjs:239`, `notitie-dossier.mjs:144`). Niet in de stille uren of de rust (`werkStil`, `notitie-dossier.mjs:240`). De tekst noemt nooit een naam of onderwerp (`notitie-dossier.mjs:139`). Een toestel dat `verlopen` meldt, wordt gemarkeerd (`notitie-dossier.mjs:246`). De tag is `dossier-<notitie>` (`notitie-dossier.mjs:245`).
- **Gegevens:** leest `push_toestel`, `app_users`; schrijft `push_toestel.verlopen`.
- **Toets:** `toets.mjs:2422` (met een nep-stuur).
- **Zekerheid:** `[gecontroleerd]`; `stilUur` en `inRust` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pushTekst`, push in `dossierRonde` | `notitie-dossier.mjs:140`, `notitie-dossier.mjs:240` |
