# Kantoor-motor: gegevens

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `kantoor_bericht` | Elk bericht in een gesprek: `id` (hooguit 120 tekens, vaak samengesteld zoals `<vraag>-a`, `<vraag>-d<i>`, `<voorstel>-aanpas<8>`), `gesprek`, `van`, `aan`, `lid` (Board), `tekst` (1 tot 6000 tekens), `actie` (jsonb met het voorstel en `gedaan`, `ja`, `nee`, `aangepast`, `vervallen`), `op`, `over` (de zaak of rij), `onderzoek` (vraag, bezig, klaar, fout), `prive` | `migraties/201-kantoor.sql:8-18`; `over` in `migraties/204-kantoor-over.sql:3`, verruimd in `migraties/207-open.sql:10-12` en `migraties/515-kantoor-meeting.sql:3-5`; `onderzoek` in `migraties/206-kantoor-onderzoek.sql:3-4`; `prive` in `migraties/514-kantoor-prive.sql:3` | `kantoor/routes.mjs`, `kantoor/motor.mjs`; lezen ook `vandaag/` (module Vandaag en dag); schrijft ook `scripts/kantoor-bericht.mjs`: één rij met een `randomUUID` als `id` (KTM-49, `scripts/kantoor-bericht.mjs:15`) |
| `kantoor_open` | De wachtrij van de motor: `soort` (chat, overleg, concept, offerte, prijsaanvraag), `medewerker`, `data` (jsonb met tekst, context, zaak, `zoekuit`, `vanChef`), `pogingen`, `niet_voor` | `migraties/201-kantoor.sql:21-29`; soorten verruimd in `migraties/507-kantoor-offerte.sql:5-6`, `migraties/509-kantoor-prijsaanvraag.sql:5-6` | `kantoor/routes.mjs` (schrijven), `kantoor/motor.mjs` (lezen, wissen) |
| `kantoor_schrijft` | De tussenstand van het antwoord dat nu geschreven wordt, per medewerker (hooguit 6000 tekens) | `migraties/201-kantoor.sql:32-37` | `kantoor/motor.mjs` (schrijven, wissen), `kantoor/routes.mjs` (lezen) |
| `kantoor_teller` | Modelaanroepen per dag | `migraties/201-kantoor.sql:40-43` | `kantoor/motor.mjs`, `kantoor/routes.mjs`, `scripts/kantoor.mjs:52` |
| `kantoor_afgewezen` | Afgewezen melding-ids | `migraties/201-kantoor.sql:46-49` | `kantoor/routes.mjs`, `kantoor/bronnen.mjs` |
| `kantoor_gemeld` | Eén rij per gemelde zaak en versie; soorten vraag, linear, offerte, afgehandeld, openhouden, prijsaanvraag, dossier, offertewijziging | `migraties/201-kantoor.sql:52-58`; soorten in `migraties/507-kantoor-offerte.sql:3-4`, `migraties/508-kantoor-afgehandeld.sql:4-5`, `migraties/509-kantoor-prijsaanvraag.sql:3-4`, `migraties/510-offertedossier.sql:33-34`, `migraties/606-offertewijziging.sql:16-18` | `kantoor/motor.mjs`, `kantoor/routes.mjs`, `kantoor/bronnen.mjs` |
| `kantoor_les` | Lessen per medewerker of voor het team, met het bericht waar ze uit kwamen; weghalen zet `weg_op` | `migraties/202-kantoor-les.sql:4-12` | `kantoor/motor.mjs`, `kantoor/routes.mjs` |
| `kantoor_recht` | Per medewerker per actie de stand (uit, voorstellen; de database staat ook `zelf` toe) | `migraties/301-ketens.sql:4-10` | `kantoor/routes.mjs`, `kantoor/motor.mjs` |
| `kantoor_lead` | LinkedIn-leads: profiel (uniek), naam, functie, bedrijf, markt, bron, notitie, status, bericht en de tijden per stap | `migraties/203-kantoor-lead.sql:5-23`; vervolg in `migraties/205-kantoor-lead-vervolg.sql:6-13` | `kantoor/leads.mjs`, `kantoor/bronnen.mjs`; ook `acquisitie/` (eigen tabel met verwijzing, `migraties/1065-acquisitie.sql:38`), `salesapp/`, `financien/`, `scripts/kantoor-leads.mjs` |
| `board_tip` | De tips van de Strategy board: dag, nr 1 tot 3, titel, wat, waarom, waar, bron (jsonb), domein, pijler, onderwerp, status, markering, todo | `migraties/616-board-tips.sql:4-28` | `kantoor/tips.mjs`; ook `groei/` en `scripts/kantoor.mjs` |
| `vraag` | Vragen en antwoorden van Vraag DZT van oktober, met rol, stand en code; RLS per vrager (sinds 21 december 2026 bij de module Assistent en gesprek, ASS-50) | `migraties/1016-vraag.sql:4-26` | `kantoor/vraag.mjs`, `scripts/` |

## Tabellen van andere modules die deze module leest of schrijft

| Tabel | Wat deze module ermee doet | Vindplaats |
|---|---|---|
| `open_rust`, `linear_stil` | Lezen voor de rust op de bureaus; `linear_stil` schrijven na een ticketactie (via `zetRust`) | `kantoor/bronnen.mjs:254-258`, `kantoor/motor.mjs:556-559`, `kantoor/motor.mjs:663` |
| `mail_threads`, `mail_messages`, `mail_weging`, `mailboxes`, `mail_bak`, `gmail_sync_state`, `mail_drafts`, `mail_actie` | Lezen voor vragen, alleen-Cc, afgehandeld, adressen, concepten en meldingen | `kantoor/bronnen.mjs:147-151`, `kantoor/bronnen.mjs:338-341`, `kantoor/bronnen.mjs:413-435`, `kantoor/bronnen.mjs:481-486`, `kantoor/bronnen.mjs:540-541`, `kantoor/motor.mjs:510`, `kantoor/motor.mjs:1144-1145` |
| `keten_mail` | Lezen: een mail die al keten is | `kantoor/bronnen.mjs:321` |
| `offerte_mail`, `factuur_mail` | Lezen: het adres voor opvolgen en herinneren | `kantoor/bronnen.mjs:325-327` |
| `offerte_versie`, `offerte`, `care_contract`, `klant` | Lezen voor de trechter, de tips, Zoek uit en de uitsluitlijst; `offerte.calculator_code` schrijven bij Nee | `kantoor/bronnen.mjs:132-133`, `kantoor/tips.mjs:54-59`, `kantoor/motor.mjs:905`, `kantoor/leads.mjs:59`, `kantoor/routes.mjs:141` |
| `offerte_inkoop` | `opvolg_code` op nee bij Nee op een opvolgconcept | `kantoor/routes.mjs:140` |
| `uur`, `gebruiker` | De uren van deze week en de norm; voornamen voor adressen en alleen-Cc | `kantoor/bronnen.mjs:209-211`, `kantoor/bronnen.mjs:474-475`, `kantoor/motor.mjs:504` |
| `instelling` | Sleutels `mailteam`, `leads_uitsluiten`, `board_tips`, `vraag_team` (Vraag DZT van oktober hoort sinds 21 december 2026 bij Assistent en gesprek, ASS-50) | `kantoor/motor.mjs:502`, `kantoor/leads.mjs:60`, `kantoor/tips.mjs:397-402`, `kantoor/vraag.mjs:109` |
| `notitie` | Lezen van de meetingnotitie voor actiepunten | `kantoor/routes.mjs:297` |
| `werkitem`, `werk_alias` | Lezen van een ticket in DZT Service | `kantoor/linear.mjs:210-219` |
| `push_toestel` | Lezen en bijwerken bij een push (die nu niet gaat, zie KTM-38) | `kantoor/motor.mjs:1174-1179` |
| `leverancier`, `leverancier_contact` | Lezen voor de lijst van leveranciers | `kantoor/leveranciers.mjs:22-25` |
| `personal_groei.leer_boek` | Alleen titel, auteur, pijler, via en één hoofdstuk, met de RLS-sleutel van de eigenaar | `kantoor/tips.mjs:61-64`, `kantoor/tips.mjs:306-315` |
| `kennis_item`, `learning.profiel`, `externe_bron`, `project`, `dossier_item` | Lezen voor de context van Vraag DZT van oktober (sinds 21 december 2026 bij de module Assistent en gesprek, ASS-50) | `kantoor/vraag.mjs:118-127` |

## Eenheden en vaste afspraken

- Dagen in Amsterdamse tijd: de teller, de dagzin, de deadlines en de tips (`kantoor/motor.mjs:48`, `kantoor/kern.mjs:272`, `kantoor/tips.mjs:33-34`).
- Uren in minuten; in de tekst als `u:mm` (`kantoor/kern.mjs:37`).
- Tekens: zie de grenzen in [flags en instellingen](flags-en-instellingen.md).
- Een id van een melding heeft een voorvoegsel voor de soort: `vraag:`, `linear:`, `keten:`, `lead:`, `offerte:`, `dossier:`, `deal:`, `stil:`, `week:`, `factuur:` en voor de context van Chief `moment:`, `agenda:`, `todo:`, `blok:`, `uren:`, `klant:`, `persoon:`, `niet:` (`kantoor/kern.mjs:274-358`, `kantoor/kern.mjs:70-89`).
