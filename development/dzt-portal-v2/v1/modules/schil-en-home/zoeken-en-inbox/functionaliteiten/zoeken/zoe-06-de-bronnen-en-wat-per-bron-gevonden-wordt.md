# ZOE-06 De bronnen en wat per bron gevonden wordt

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van wat doorzocht wordt. Per bron staat vast welke velden meetellen, wat de titel en de contextregel van een treffer zijn, waar de link heen gaat en in welke volgorde de treffers staan.
- **Stand in v1:** aan. Twaalf bronnen, in de volgorde van het scherm (`zoek/zoek.mjs:74-77`).
- **Wie:** per bron, zie [ZOE-03](zoe-03-rechten-per-bron.md).
- **Schermen:** geen eigen scherm; de groepen in het zoekvenster volgen deze lijst.
- **Routes, functie of taak:** `BRONNEN` (`zoek/zoek.mjs:77-166`), elk met `sql(r)` dat de query en de argumenten geeft: `$1` de zoekvraag, `$2` de limiet (`zoek/zoek.mjs:74-76`). Deel van `GET /api/zoek`.
- **Regels:**

  | Bron (label) | Doorzochte velden | Ook gevonden via | Context van een treffer | Link in Command | Volgorde | Vindplaats |
  |---|---|---|---|---|---|---|
  | `klanten` (Klanten) | naam, adres | nee | "via" met de naam van de klant waar hij onder valt, "inactief" | `#klant/<id>` | actief eerst, dan `ts_rank`, dan naam | `zoek/zoek.mjs:78-81`, `zoek/zoek.mjs:49` |
  | `projecten` (Projecten) | naam, code | de klant | code, "gearchiveerd" | `#klant/<klant>` | eigen treffer eerst, actief eerst, naam | `zoek/zoek.mjs:83-88`, `zoek/zoek.mjs:50` |
  | `projecttaken` (Projecttaken) | tekst, sleutel | het project en de klant, alleen met `werk.gebruiken` | sleutel, project, klant, status, deadline | adres op Projecten | eigen treffer eerst, niet-klaar eerst, nieuwste id eerst | `zoek/zoek.mjs:92-103`, `zoek/zoek.mjs:51` |
  | `tickets` (Tickets) | sleutel, titel, omschrijving | de klant en het project, alleen met `werk.gebruiken` | sleutel, klant, status | adres op Service | eigen treffer eerst, open voor dicht, laatst gewijzigd eerst | `zoek/zoek.mjs:104-114`, `zoek/zoek.mjs:52` |
  | `notities` (Notities) | titel, tekst | nee | klant, project, datum van wijziging, "privé" | `#notitie/<id>` | laatst gewijzigd eerst | `zoek/zoek.mjs:115-120`, `zoek/zoek.mjs:53` |
  | `dossier` (Klantdossier) | tekst, antwoord | nee | soort (Afspraak, Open vraag, Stap, Opmerking, Mail te sturen), klant, stand | `#klant/<klant>` | laatst gewijzigd eerst | `zoek/zoek.mjs:121-126`, `zoek/zoek.mjs:54` |
  | `offertes` (Offertes) | nummer, titel | de klant | nummer, klant, status, datum | `#offerte/<id>` | eigen treffer eerst, nieuwste datum eerst | `zoek/zoek.mjs:127-130`, `zoek/zoek.mjs:55` |
  | `facturen` (Facturen) | nummer, omschrijving, referentie | de klant | klant, status, datum | `#factuur/<id>` | eigen treffer eerst, zonder datum eerst, dan nieuwste datum | `zoek/zoek.mjs:131-135`, `zoek/zoek.mjs:56` |
  | `mail` (Mail) | onderwerp van het gesprek; afzender en tekst van een bericht | nee | afzender en datum van het laatste bericht dat niet gewist is | `#gesprek/<id>` | laatst ontvangen eerst | `zoek/zoek.mjs:138-150`, `zoek/zoek.mjs:57-58` |
  | `concepten` (Concepten) | onderwerp, tekst | nee | "aan" met de eerste geadresseerde, datum van wijziging | `#concept/<id>` | laatst gewijzigd eerst | `zoek/zoek.mjs:151-157`, `zoek/zoek.mjs:59` |
  | `kennis` (Kennisbank) | titel, component, symptoom, oplossing, inhoud | nee | component, soort, status | adres van het artikel op het portaal | treffer in de titel eerst, dan titel | `zoek/zoek.mjs:158-160`, `zoek/zoek.mjs:60` |
  | `rapporten` (Rapporten) | titel van het klantdocument | de klant | klant, project, datum | `#klant/<klant>` | eigen treffer eerst, nieuwste datum eerst | `zoek/zoek.mjs:161-165`, `zoek/zoek.mjs:61` |

  - De titel van een project is "klant – project"; staat de naam van de klant al in de projectnaam, dan alleen de projectnaam (`zoek/zoek.mjs:84-85`).
  - Een taak uit het werkitem-bestand (soort `taak`) staat niet bij Tickets (`zoek/zoek.mjs:113`).
  - Bij projecttaken en tickets zoekt elke tak in zijn eigen index; daarna worden de rijen opgehaald. De kop noemt als reden dat een OR over drie tabellen geen index kon gebruiken (`zoek/zoek.mjs:89-97`).
  - De titel van een factuur is het nummer of "Concept", met de omschrijving erachter (`zoek/zoek.mjs:132`). Een gesprek of concept zonder onderwerp heet "(geen onderwerp)" (`zoek/zoek.mjs:143`, `zoek/zoek.mjs:152`).
  - Datums in de context hebben de vorm DD-MM-JJJJ; bij notities, mail en concepten in de tijdzone Europe/Amsterdam (`zoek/zoek.mjs:64`, `zoek/zoek.mjs:116`, `zoek/zoek.mjs:143`, `zoek/zoek.mjs:153`).
  - De links buiten Command staan in [ZOE-05](zoe-05-zoeken-buiten-command-de-teamstand.md).
- **Gegevens:** leest `klant`, `project`, `projectstap`, `werkitem`, `gebruiker`, `notitie`, `dossier_item`, `offerte`, `factuur`, `mail_threads`, `mail_messages`, `mailbox_grants`, `app_users`, `mail_weging`, `mail_drafts`, `kennis_item` en `klant_document`.
- **Toets:** `zoek/toets.mjs` (regels 79-125).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `BRONNEN` | `zoek/zoek.mjs:77` |
| `DOC` | `zoek/zoek.mjs:48` |
| `DAG` (datumvorm) | `zoek/zoek.mjs:64` |
| `DICHT_SQL` (welke statussen dicht zijn) | `werk/kern.mjs:29` |
| `KENNIS_LINK` | `learning/link.mjs:3` |
