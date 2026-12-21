# SVC-58 Vergelijken met Linear

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een proefimport zonder schrijven: alle issues uit Linear naast wat er in DZT staat (wat ontbreekt, wat in Linear later nog wijzigde, opmerkingen en bijlagen die DZT niet heeft). Met `doorvoeren` neemt hij een latere wijziging over, alleen op een item dat in DZT niet is aangeraakt.
- **Stand in v1:** handmatig, met `npm run werk -- vergelijk` (`scripts/werk.mjs:74`). `[gecontroleerd]`.
- **Wie:** wie het script draait.
- **Schermen:** geen.
- **Routes, functie of taak:** `vergelijk` (`werk/spiegel.mjs:429-490`).
- **Regels:** zonder `doorvoeren` schrijft hij niets (`werk/spiegel.mjs:420-421`). Een issue dat als melding bij een apparaat staat, telt apart (`werk/spiegel.mjs:448`). Doorvoeren alleen als het item geen eigen werklogregel en geen audit heeft; anders heet het conflict en wint DZT (`werk/spiegel.mjs:457-467`). Een item dat nu pas dicht gaat, krijgt het tijdstip uit Linear als sluitdatum (`werk/spiegel.mjs:470-471`). Issues met 50 opmerkingen worden apart genoemd (`werk/spiegel.mjs:480`).
- **Gegevens:** leest `werkitem`, `werkbericht`, `werkbijlage`, `apparaat_melding`, `audit_event`; met doorvoeren schrijft hij als SVC-54.
- **Toets:** geen toets gevonden in de gelezen kopregels `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vergelijk` | `werk/spiegel.mjs:429` |
