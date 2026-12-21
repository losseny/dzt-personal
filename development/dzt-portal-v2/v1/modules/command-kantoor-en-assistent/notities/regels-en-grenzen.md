# Notities: regels en harde grenzen

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Privé blijft bij de maker.** Elke route filtert op `ZICHTBAAR`; het agent-account ziet nooit privé (`notities.mjs:42-44`). Privé gaat niet naar een model: de AI-check en de dossierronde slaan privé over (`notitie-ai.mjs:92`, `notitie-dossier.mjs:231`); een privé-notitie maakt geen todo (`notities.mjs:171`).
- **Niets gaat verloren.** Elke wijziging, aanvulling en terugzetting bewaart de vorige stand (`notities.mjs:81-86`); `notitie_versie` kan alleen groeien (`migraties/020-notities.sql:40`). Weghalen is een markering (`notities.mjs:325`).
- **Gelijktijdig wijzigen.** `PUT /api/notities/:id` vraagt `row_version`; een verschil geeft 409 (`notities.mjs:287-288`). Lezen voor wijzigen vergrendelt de rij (`notities.mjs:76`). Aanvullen en terugzetten vragen geen versie (`notities.mjs:304-321`).
- **Idempotent maken.** Dezelfde `uuid` geeft dezelfde notitie; van een ander 409 (`notities.mjs:273-279`). Dossierregels, AI-todo's, mails en projecttaken hebben een vaste sleutel en worden niet dubbel (`notities.mjs:213-217`, `notitie-ai.mjs:112-115`, `notitie-dossier.mjs:170`, `notitie-dossier.mjs:182`, `notitie-dossier.mjs:291`). Elke `POST` gaat door de mutatielaag van de server met Idempotency-Key (zie module Server).
- **Een Nee komt niet terug.** Een dossierregel die met Nee wegging, houdt zijn sleutel; de ronde zet dezelfde tekst niet opnieuw (`notitie-dossier.mjs:170`, commentaar `notitie-dossier.mjs:9-10`). Zelf dezelfde tekst invullen zet hem wel terug (`notities.mjs:215`).
- **Een model verzint geen deadline, adres of oppakker.** Een deadline telt alleen als de zin letterlijk in de tekst staat en binnen 366 dagen valt (`notitie-dossier.mjs:89-90`, `notitie-ai.mjs:56-57`); een adres komt uit de eigen mailgeschiedenis (`notitie-dossier.mjs:102-119`); een oppakker moet een voornaam van het team zijn (`notitie-dossier.mjs:92`, `notities.mjs:230`).
- **Nooit versturen.** Een mail uit een notitie wordt hooguit een voorstel in Concepten; Gmail wordt in de ronde niet aangeroepen (`notitie-dossier.mjs:204-205`, commentaar `notitie-dossier.mjs:18-21`).
- **Een mail aan een derde noemt de klant niet.** Anders `geweigerd` met `noemt_klant` (`notitie-dossier.mjs:200-202`).
- **Grenzen per dag:** hooguit 10 mailvoorstellen (`notitie-dossier.mjs:37`), 10 todo's zonder Ja (`notitie-dossier.mjs:38`), 10 AI-todo's naar Kleine to-do's (`notitie-ai.mjs:18`).
- **Push zonder inhoud.** Alleen aantallen, niet in stille uren of rust (`notitie-dossier.mjs:139-145`, `notitie-dossier.mjs:240`).
- **Log zonder inhoud.** Bij de foto alleen de foutcode (`notities.mjs:157`); bij de ronde id, fout en tellingen (`server.mjs:2330`); de commentaren zeggen "In het log alleen ids en codes" (`notitie-ai.mjs:13`, `notitie-dossier.mjs:23`).
- **De foto wordt niet bewaard.** De route geeft alleen tekst terug; audit alleen het aantal tekens (`notities.mjs:162-163`).
- **Alleen de eigenaar** voor het dossier, de foto en het todo-besluit (zie [notities.md](notities.md), Wie mag wat).
- **Grootte van een verzoek:** `/api/notities` en `/api/notities/:id` hooguit 400.000 bytes; `/api/notitiefoto` hooguit 7.100.000 bytes; de rest van de routes van deze module de standaard 65536 bytes (`server.mjs:1621`).
- **Audit.** Acties die de module schrijft: `notitie.aangemaakt` (`notities.mjs:280`), `notitie.gewijzigd` (`notities.mjs:300`), `notitie.aangevuld` (`notities.mjs:309`), `notitie.teruggezet` (`notities.mjs:319`), `notitie.verwijderd` (`notities.mjs:326`), `notitie.vraag` (`notities.mjs:146`), `notitie.foto` (`notities.mjs:162`), `notitie.todo` (`notities.mjs:179`), `dossier.zelf` (`notities.mjs:219`), `dossier.besluit` (`notities.mjs:248`), `projectstap.weg` (`notities.mjs:239`), `projectstap.nieuw` (`notitie-dossier.mjs:296`), `instelling.notion_notities` (`notion-notities.mjs:132`). Zonder audit: Nee op een AI-todo (`notities.mjs:174`), een andere klant zonder andere wijziging (`notities.mjs:297-298`), alles wat de dossierronde in `dossier_item` en `notitie_mail` zet (`notitie-dossier.mjs:166-186`), de Notion-status (`notitie-dossier.mjs:318-330`).

## Ingang voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pak`, `bewaar`, `ZICHTBAAR`, `kijker` | `notities.mjs:75`, `notities.mjs:81`, `notities.mjs:42`, `notities.mjs:44` |
