# VND-11 Volgende afspraak, wat gelezen is en wat Chief vandaag deed

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan Open staan de volgende afspraak met de vertrektijd, welke bronnen niet gelezen zijn en tellingen van wat Chief vandaag deed (concepten, taken, afgevinkt).
- **Stand in v1:** aan (`vandaag/open.mjs:405-419`, `vandaag/open.mjs:506-514`).
- **Wie:** de eigenaar.
- **Schermen:** Open in Command (`app.js:7684-7686`); het startscherm; `GET /api/takenlijst` neemt de volgende afspraak over ([VND-19](../todo-en-takenlijst/vnd-19-de-takenlijst-lezen.md)).
- **Routes, functie of taak:** `volgende` (`vandaag/open.mjs:406`), `gelezen` (`vandaag/open.mjs:415`), `leesGedaan` (`vandaag/open.mjs:506`).
- **Regels:**
  - Volgende: de eerste afspraak die geen reistijd is; vertrek = het begin van een reisblok dat hooguit 15 minuten ervoor eindigt; zonder reisblok bij een afspraak op locatie `geenReistijd` (`vandaag/open.mjs:406-412`). Privé-sport valt weg (`vandaag/open.mjs:605`).
  - Gelezen: per bron waar of niet waar; 0 = hoort niet bij deze gebruiker (`vandaag/open.mjs:414-419`).
  - Wat Chief deed: tellingen sinds middernacht in Amsterdam uit `mail_drafts` (bron ai), `mail_actie` (todo gedaan), `mail_bak` (Klaar) en `audit_event` (`todo.klaar`, `keten.afgevinkt`, zonder dubbeltelling) (`vandaag/open.mjs:501-514`). Een fout = `null`, nooit 0 (`vandaag/open.mjs:532-533`).
- **Gegevens:** leest `mail_drafts`, `mail_actie`, `mail_bak`, `audit_event`, `app_users`.
- **Toets:** `vandaag/toets.mjs:812` `[onbekend]` of `leesGedaan` gedekt is.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgende`, `gelezen`, `leesGedaan` | `vandaag/open.mjs:405-514` |
