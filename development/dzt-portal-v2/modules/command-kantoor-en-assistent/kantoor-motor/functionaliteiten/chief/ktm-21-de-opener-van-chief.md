# KTM-21 De opener van Chief

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** als de eigenaar het gesprek met Chief opent, zegt Chief meteen iets: een groet, de volgende afspraak of de samenvatting van de dag en wat voorgaat. Daarnaast een kaart met dezelfde feiten voor het scherm.
- **Stand in v1:** aan; geen model (`kantoor/routes.mjs:335`). De bron wordt op de achtergrond klaargezet door de taak `kantoor-opener` (KTM-36 en [achtergrondtaken](../../achtergrondtaken.md)). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het Chief-gesprek op Vandaag (`app.js:6830`; module Vandaag en dag); Open leest hem ook (`vandaag/open.mjs:529`).
- **Routes, functie of taak:** `GET /api/kantoor?opener` en `?opener=ververs` (`kantoor/routes.mjs:336-340`); `vulOpener` (`kantoor/routes.mjs:79-89`); `opener` (`kantoor/kern.mjs:130-153`); `server.kantoor.opener` (`server.mjs:1681-1683`).
- **Regels:** een klaargezette bron van hooguit 10 minuten oud wordt meteen gebruikt; anders, of met `ververs`, wordt hij nu gemaakt (`kantoor/routes.mjs:338`). De groet en de volgende afspraak rekent `opener` pas bij het vragen uit (`kantoor/routes.mjs:75-77`, `kantoor/kern.mjs:131-134`). Met Je dag (uit `vandaag/dag.mjs`) de samenvatting en Let op; een Let op van vandaag die al begon valt weg (`kantoor/kern.mjs:136-138`). Een fout in Je dag neemt de opener niet mee (`kantoor/routes.mjs:83-86`). De bron staat in het geheugen van het proces (`kantoor/routes.mjs:78`).
- **Gegevens:** via de bronnen (KTM-02, KTM-23); geen eigen tabel.
- **Toets:** `kantoor/toets.mjs:455`, `kantoor/toets.mjs:564`, `kantoor/toets.mjs:1720`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `?opener`, `vulOpener`, `openerNu`, `opener`, `warmOpener` | `kantoor/routes.mjs:336`, `kantoor/routes.mjs:79`, `kantoor/routes.mjs:117`, `kantoor/kern.mjs:130`, `server.mjs:1828` |
