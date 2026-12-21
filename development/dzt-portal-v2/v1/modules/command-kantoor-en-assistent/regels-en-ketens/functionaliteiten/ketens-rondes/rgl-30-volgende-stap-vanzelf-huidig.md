# RGL-30 De volgende stap vanzelf huidig

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in dezelfde ronde als RGL-29 krijgt een open zakelijke keten zonder Huidige stap en zonder stap op Te bevestigen zijn eerste open stap als Huidige stap. Een mailstap blijft op Open. Met de flag uit alleen een audit. Nooit Klaar.
- **Stand in v1:** schaduw; schrijven achter de flag `ketens.volgende` (beginwaarde false, `migraties/304-keten-vanzelf.sql:4-6`, `server.mjs:1836`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** taak `keten-vanzelf` (`server.mjs:1833-1839`); `volgendeRonde` (`ketens/mailsync.mjs:234-254`), `volgendeKandidaten` (`ketens/mailsync.mjs:168-178`).
- **Regels:**
  - Kandidaat: keten zakelijk, niet Klaar of Gepauzeerd; geen stap op Huidige stap of Te bevestigen; de volgende stap staat op Open en is geen `draft` (`ketens/mailsync.mjs:171-175`). Staat de eerste op Wacht, dan niets (commentaar `ketens/mailsync.mjs:164`).
  - Hooguit `MAX_STAPPEN` (5) per ronde (`ketens/mailsync.mjs:238`).
  - Schaduw: één audit `keten.volgende_schaduw` per stap per dag (`ketens/mailsync.mjs:240`).
  - Echt: eerst opnieuw lezen en keuren, dan `maakHuidig` (RGL-22) dat zelf nog eens keurt; audit `keten.volgende` of `keten.volgende_onbekend` met de foutcode (`ketens/mailsync.mjs:241-251`).
- **Gegevens:** leest `audit_event`; schrijft `audit_event` en bij echt de stap.
- **Toets:** `ketens/toets.mjs:366`, `ketens/toets.mjs:386`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgendeRonde`, `volgendeKandidaten` | `ketens/mailsync.mjs:234`, `ketens/mailsync.mjs:168` |
