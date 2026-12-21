# Nachtelijke back-up van Neryx naar R2 inrichten (18 tot en met 20 december 2026)

- **Wat het is:** het verslag van het inrichten van de nachtelijke databaseback-up van Neryx naar Cloudflare R2 (PRO-1456,
  taak 8 in [taken.md](taken.md)), met de stappen zo dat een collega ze kan herhalen.
- **Wie:** Losseny voerde alles uit (Cloudflare, de server, zijn Mac); Claude stelde de stappen op en las de uitvoer.
- **Wanneer:** vrijdag 18 december 2026 (fase 1 en 2) en zondag 20 december 2026 (fase 3).
- **Opdracht:** mail van Dennie, 11 december 2026 ([mail](mail/2026-12-11-nachtelijke-databaseback-up-dennie.md)).
- **Waarom dit bestand bestaat:** vastleggen wat er is ingericht en bewezen, en hoe, voordat het aan Dennie wordt gemeld.
- **Voorganger:** de controle van 9 december 2026 ([2026-12-09-back-up-controle.md](2026-12-09-back-up-controle.md)).

## Stand

- **Fase 1 tot en met 4 klaar** [gecontroleerd]: bucket en token in Cloudflare, de timer draait (nachtruns 19 en 20 december 2026
  gelukt), terugzetten uit R2 geslaagd, en de meldingen naar support@ staan aan en zijn getest.
- **Open:** bevestigen dat de drie testmails in de mailbox van support@ staan; Dennie melden (fase 5); de commit `c264a95` in neryx
  naar GitHub en `prod` pushen.

## Fase 1: Cloudflare

| Stap | Wat | Uitkomst |
|---|---|---|
| 1.1 | Rol nakijken | Onder Manage account staan alleen "Abuse & enforcement" en "Settings", geen "Members". Super Administrator *waarschijnlijk* niet [onbekend] |
| 1.2 | R2 aanzetten in **"Dennie@dztechnologies.nl's Account"** | Aan, $0 per maand; kosten alleen boven het gratis deel (10 GB opslag), op de kaart die al op het account stond. Akkoord Dennie, 16 december 2026 (*"Wat moet dat moet"*), op de vraag die de betaalmethode noemde ([mail](mail/2026-12-16-r2-bucket-zelf-en-toegang-cloudflare.md)) |
| 1.3 | Bucket `neryx-db-backup` | EU-jurisdictie (besluit Losseny, 18 december 2026: *"ja eu"*), storage class Standard, Public Access uit |
| 1.4 | Token `neryx-db-backup-prod` | Object Read & Write, alleen deze bucket, TTL Forever |

**Let op bij herhalen:** Cloudflare springt bij R2 naar het eigen account van de gebruiker ("Default account"). Kijk in de
tab of linksboven of er "Dennie@dztechnologies.nl's Account" staat voordat je iets aanzet.

## Fase 2: de server (prod, `administrator@100.64.0.2`)

- **2.1 Nagekeken** [gecontroleerd]: `db-backup.sh`, `db-backup.service` en `db-backup.timer` in `~/support+/live/infra/backup/`
  zijn gelijk aan neryx `61a3cd6` (sha256); de publieke sleutel in `~/backups/age-recipient.txt` begint met `age1gw6s`, gelijk aan de
  sleutel op de Mac van Losseny (`~/.config/neryx-backup.key`); tijdzone `Etc/UTC`; database-container `live-db-1`.
- **2.2 Het token** staat alleen in `~/backups/r2.env` op prod (rechten 600), met het adres `https://<account-id>.eu.r2.cloudflarestorage.com`.
  Niet op de Mac en niet in de kluis (voorstel Claude, 18 december 2026, uitgevoerd door Losseny). Kwijt: in Cloudflare een nieuw token maken.
  - **Valkuil:** bij het plakken in nano kwamen er 31 spaties achter de Access Key ID (rclone: *"Credential access key has length 63,
    should be 32"*). Nakijken zonder de sleutels te tonen: `awk -F= '/^RCLONE/{print $1, length($2)}' ~/backups/r2.env`
    (verwacht: ENDPOINT 68, ACCESS_KEY_ID 32, SECRET_ACCESS_KEY 64). Spaties weghalen:
    `sed -i '/^RCLONE_CONFIG_R2_ACCESS_KEY_ID=/s/ //g' ~/backups/r2.env`.
  - Verbinding testen: `docker run --rm --env-file ~/backups/r2.env rclone/rclone:1.68 lsf r2:neryx-db-backup && echo VERBINDING-OK`.
- **2.3 Eerste back-up met de hand** (zonder sudo): `~/support+/live/infra/backup/db-backup.sh`. Uitkomst [gecontroleerd]: 18 december 2026,
  14:55:01 tot 14:58:51 UTC, `exit 0`, `supportplus-2026-12-18.dump.age`, 607.955.621 bytes. pg_dump gaf dezelfde waarschuwingen over
  "circular foreign-key constraints" (hypertable, chunk, continuous_agg) als op 9 december 2026.
- **2.4 De timer** (met sudo): `db-backup.service` en `.timer` naar `/etc/systemd/system/`, `systemctl daemon-reload`,
  `systemctl enable --now db-backup.timer`. Uitkomst [gecontroleerd]: `enabled`, eerste run zaterdag 19 december 2026, 03:10 UTC.
  - Het sudo-wachtwoord van `administrator` stond nergens beschreven (gezocht in dzt-personal, roadmap, neryx-plans en de docs van
    neryx). Losseny vond het op 18 december 2026 (gezegd door Losseny: *"ik heb de sudo wachtwoord"*). Waar het staat: [onbekend].

## Fase 3: terugzetten uit R2 (Mac van Losseny, 20 december 2026)

Zonder token op de Mac: de back-up komt via SSH van de server en wordt op de Mac ontsleuteld; niets ontsleuteld op schijf.

```
docker run -d --name neryx-hersteltest -e POSTGRES_USER=supportplus -e POSTGRES_PASSWORD=test timescale/timescaledb:2.25.2-pg16
docker exec neryx-hersteltest psql -U supportplus -d supportplus -c "CREATE EXTENSION IF NOT EXISTS timescaledb; SELECT timescaledb_pre_restore();"
ssh administrator@100.64.0.2 'docker run --rm --env-file ~/backups/r2.env rclone/rclone:1.68 cat r2:neryx-db-backup/supportplus-2026-12-18.dump.age' \
  | age -d -i ~/.config/neryx-backup.key \
  | docker exec -i neryx-hersteltest pg_restore -U supportplus -d supportplus 2> ~/hersteltest-fouten.txt
docker exec neryx-hersteltest psql -U supportplus -d supportplus -c "SELECT timescaledb_post_restore();"
```

Daarna per tabel `count(*)` op de test en op prod, met dezelfde query (alle tabellen in `public`, via `query_to_xml`).

**Uitkomst** [gecontroleerd]:

- **Fouten bij het terugzetten: 0**; `exit 0`; pre- en post-restore gaven `t`.
- **65 tabellen**, op de test en op prod evenveel; geen tabel ontbreekt. (Op 9 december 2026 werden er 66 genoemd; het verschil is niet
  uitgezocht [onbekend]. Beide tellingen van 20 december 2026 gebruiken dezelfde query.)
- **45 tabellen precies gelijk**, onder meer `sites` 11, `users` 8, `organizations` 5, `cameras` 237.
- **18 tabellen op prod groter**: prod liep door na de back-up van 18 december 2026, 14:55 UTC, tot de telling op 20 december 2026
  (onder meer `camera_statuses` +203.513, `log_entries` +196.289, `service_statuses` +23.132, `tickets` +1).
- **2 tabellen op prod kleiner**, door opruimen in de code:

| Tabel | Hersteld | Prod | Verschil | Verklaring |
|---|---|---|---|---|
| raid_snapshots | 21.908 | 21.886 | -22 | Elk uur weg na 7 dagen (`server/tasks/background.py`, `ai_analysis_sweep`); op 9 december 2026 op prod nagekeken |
| agent_events | 105.052 | 95.867 | -9.185 | `neryx_trim_events` in `server/tasks/background.py` haalt `agent_events` ouder dan 8 dagen weg (Gevonden, Claude, 20 december 2026, in de lokale code). Op prod niet nagekeken: *waarschijnlijk* |

## Nachtruns (19 en 20 december 2026)

[gecontroleerd, `journalctl -u db-backup` en `rclone lsl` op 20 december 2026]

| Run | Start (UTC) | Grootte | Uitkomst |
|---|---|---|---|
| 18 december 2026, met de hand | 14:55:01 | 607.955.621 bytes | gelukt |
| 19 december 2026, timer | 03:10:13 | 613.535.631 bytes | gelukt (klaar 03:13:54) |
| 20 december 2026, timer | 03:10:12 | 622.919.405 bytes | gelukt (klaar 03:13:48) |

## Fase 4: meldingen naar support@ (20 december 2026)

- **Keuze** (besluit Losseny, 20 december 2026: *"ja doe optie A"*): op de server met systemd. Afgewezen voor nu: in Neryx zelf (meer werk,
  zelfde gat) en een dienst van buiten (nieuwe externe dienst, akkoord Dennie nodig).
- **Gebouwd** in neryx, commit `c264a95` (branch `backup-melding`, gemerged in de lokale `main`, nog niet gepusht), map `infra/backup/`:
  - `db-backup.service` kreeg `OnFailure=db-backup-failed.service`; `db-backup-failed.sh` mailt de laatste 30 regels van het logboek.
  - `db-backup-check.sh` met een timer om 07:00 UTC: mail als de nieuwste back-up in R2 26 uur of ouder is, als er geen is, of als R2
    niet te lezen is.
  - `backup-alert.sh` mailt met het account in de prod-`.env` (`SP_SMTP_*`, alle vijf gevuld, nagekeken op 20 december 2026); het
    wachtwoord blijft in dat bestand.
  - README van de back-up bijgewerkt (installeren, meldingen testen, terugzetten met TimescaleDB); in de hoofd-README de plek van de
    sleutel (Mac van Losseny) en van het token.
- **Getest op de Mac** (Debian-container, nep-`docker`): verse back-up geen mail; te oud, geen back-up en R2 onleesbaar elk een mail.
- **Op prod gezet** met `scp` (niet met `git push prod main`: dat rolt de hele app uit). sha256 van de vijf bestanden gelijk aan de repo;
  `db-backup-check.timer` aan, eerste run maandag 21 december 2026, 07:00 UTC.
- **Getest op prod** [gecontroleerd, 20 december 2026]:
  - Mailen: `backup-alert.sh "Test" ...` gaf `alert sent to support@dztechnologies.nl`.
  - Gemiste run: `MAX_AGE_HOURS=0 db-backup-check.sh` gaf `alert sent ...`, `exit 1`.
  - Mislukte run: met `R2_BUCKET=bestaat-niet` faalde `db-backup.service` om 11:43:32 UTC; `db-backup-failed.service` gaf om 11:43:36
    `alert sent to support@dztechnologies.nl`. Daarna `R2_BUCKET` weg (nagekeken) en `reset-failed`.
  - Of de drie mails in de mailbox van support@ staan: [onbekend]; in de mailbox van Losseny staan ze niet.
- **Niet gedekt:** een server die helemaal uitvalt; dan draait de controle ook niet.

## Wat nog moet

- [x] De nachtruns van 19 en 20 december 2026 nakijken: beide gelukt.
- [ ] Opruimen op de Mac: container `neryx-hersteltest`, image `timescale/timescaledb:2.25.2-pg16`, `~/hersteltest-fouten.txt`,
      `~/telling-hersteld.txt`, `~/telling-prod.txt`.
- [x] Fase 4: meldingen gebouwd en getest. Nog: bevestigen dat de mails bij support@ binnenkomen.
- [ ] Fase 5: Dennie melden (R2 aan op de kaart van het account; token alleen op prod; sleutel om te ontsleutelen alleen op de Mac).
- [x] README van de back-up in neryx aangepast (commit `c264a95`). Nog: pushen naar GitHub en `prod`.
- [ ] Token en herstelsleutel in de kluis: taak **PRO-1514** in het portaal (aangemaakt 20 december 2026 op verzoek van Losseny,
      status wacht, op de keuze van de kluis). De plek van het sudo-wachtwoord: nog niet vastgelegd.
- [x] Kennisbank (op verzoek van Losseny, 20 december 2026: *"al deze kennis gedetailleerd in de kennis bank"*), beide op "Geverifieerd (DZT)" gezet (besluit Losseny, 20 december 2026: *"ja zet ze op getest"*):
      [hoofdartikel](https://portal.dztechnologies.dev/kennis/83eb2d8d45ba52021c757794c0ab2f1a) (hoe het werkt, waar alles staat,
      controleren, terugzetten, opnieuw inrichten, meldingen testen, valkuilen) en
      [troubleshooting](https://portal.dztechnologies.dev/kennis/686dfae07f347d78dc241c969f15cae3) (wat te doen bij elke mail
      "[Neryx back-up]").

## Logboek

- **18 december 2026** (Losseny voerde uit, Claude schreef): fase 1 en 2.
- **20 december 2026** (Losseny voerde uit, Claude vergeleek de tellingen en schreef): fase 3, terugzetten uit R2 geslaagd.
- **20 december 2026** (besluit Losseny: optie A; Claude bouwde, Losseny installeerde en testte op prod): nachtruns nagekeken, fase 4.
- **20 december 2026** (Losseny vroeg; Claude deed het): taak PRO-1514 (kluis) en twee kennisartikelen.
- **20 december 2026** (besluit Losseny: *"ja zet hem op klaar"*; Claude deed het): PRO-1456 in het portaal op klaar, met de uitkomst in de omschrijving.
- **21 december 2026** (Losseny vroeg; Claude deed het): vijf projecttaken voor het back-upwerk in het portaal, PRO-1545 tot en met PRO-1549, op klaar; de twee kennisartikelen als PRO-1543 en PRO-1544. Zie [taken-in-portaal-2026-12-21.md](../../planning/2026/december/taken-in-portaal-2026-12-21.md).
