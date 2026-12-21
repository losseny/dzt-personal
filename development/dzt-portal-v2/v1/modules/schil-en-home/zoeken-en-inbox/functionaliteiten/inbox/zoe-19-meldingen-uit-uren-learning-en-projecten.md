# ZOE-19 Meldingen uit Uren, Learning en Projecten (migratie 1105)

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** sinds de migratie "het belletje modulebreed" maakt de database ook meldingen bij een beoordeelde urenweek, bij ingeleverde en beoordeelde opdrachten in Learning, bij nieuws, bij een taak die op Wacht gaat en bij een geblokkeerd item. De triggers staan in de migratie van de inbox; de tabellen horen bij andere modules.
- **Stand in v1:** aan.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** zeven triggerfuncties uit `migraties/1105-inbox-breed.sql`, zie de tabel.
- **Regels:**

  | Gebeurtenis | Ontvanger | Soort en app | Sleutel | Vindplaats |
  |---|---|---|---|---|
  | Een urenweek krijgt de status `goedgekeurd` of `teruggestuurd` door een ander dan de medewerker | de medewerker | `uren`, `uren`; pad `#week/<week>` | `uurweek:<week>:<status>:<tijdstip van beoordelen>` | trigger `migraties/1105-inbox-breed.sql:24-25`; geldende functie `migraties/1201-uren-opmerking.sql:5-12` |
  | Een opdracht van de route wordt ingeleverd | de begeleider uit het profiel | `opdracht`, `learning`; pad `#overzicht` | `inlevering:<id>` | `migraties/1105-inbox-breed.sql:34-46` |
  | Een ingeleverde opdracht wordt `goed` of `terug` | de deelnemer | `opdracht`, `learning`; pad `#stuk/<stuk>` | `inlevering:<id>:<status>` | `migraties/1105-inbox-breed.sql:40-42` |
  | Een losse opdracht wordt ingeleverd | elke keurder van die rij | `opdracht`, `learning`; pad `#keur/<opdracht>/<deelnemer>` | `extra:<opdracht>:<deelnemer>:<tijdstip van inleveren>` | `migraties/1105-inbox-breed.sql:50-54` |
  | Een ingeleverde losse opdracht wordt `goed` of `terug` | de deelnemer | `opdracht`, `learning`; pad `#extra/<opdracht>` | `extra:<opdracht>:<tijdstip van beoordelen>:<status>` | `migraties/1105-inbox-breed.sql:55-57` |
  | Nieuws met een schrijver | elk account behalve de schrijver, of alleen de genoemde rollen | `nieuws`, `portaal`; pad `#nieuws` | `nieuws:<id>` | `migraties/1105-inbox-breed.sql:65-70` |
  | Een projecttaak gaat op `wacht` | de leider van het project | `project`, `projecten`; pad `#project/<project>/<taak>` | `stapwacht:<id>:<datum van vandaag>` | trigger `migraties/1105-inbox-breed.sql:83-84`; geldende functie `migraties/1254-inbox-taak-open.sql:14-18` |
  | Een werkitem met een project gaat op `wacht` | de leider van het project | `project`; `service` bij een ticket en anders `projecten` | `itemwacht:<id>:<datum van vandaag>` | `migraties/1105-inbox-breed.sql:86-93` |
  | Een relatie `blokkeert` komt erbij tussen twee open items, waarvan het geblokkeerde in een project zit | de leider van het project | `project`; `service` of `projecten` | `blokkeert:<van>:<naar>:<leider>` | `migraties/1105-inbox-breed.sql:97-108` |

  - De titel van de melding over een urenweek is "Week <nummer> <status>", bij goedkeuren met een opmerking aangevuld met ", met een opmerking"; de tekst van de opmerking of de reden staat er niet in (`migraties/1201-uren-opmerking.sql:7-8`, `migraties/1105-inbox-breed.sql:4`).
  - De functies voor Learning draaien als `SECURITY DEFINER` met een vaste `search_path`, omdat de tabellen van Learning rijbeveiliging hebben (`migraties/1105-inbox-breed.sql:27-29`, `migraties/1105-inbox-breed.sql:34`).
  - Nieuws zonder schrijver (`door` leeg) meldt niets (`migraties/1105-inbox-breed.sql:70`).
  - De leider komt uit `inbox_leider`: alleen van een project dat niet is afgerond (`migraties/1105-inbox-breed.sql:75`). De datum van vandaag is die in de tijdzone Europe/Amsterdam (`migraties/1105-inbox-breed.sql:76`).
  - De migratie voegt voor de titel van een losse opdracht de kolom `learning.extra.titel` toe (`migraties/1105-inbox-breed.sql:31`).
  - De algemene regels van [ZOE-15](zoe-15-een-melding-maken-inbox-meld.md) gelden.
- **Gegevens:** leest `uur_week`, `learning.inlevering`, `learning.stuk`, `learning.profiel`, `learning.extra`, `learning.nieuws`, `projectstap`, `werkitem`, `werkrelatie`, `project`, `gebruiker`; schrijft `inbox`.
- **Toets:** `inbox/toets.mjs` (regels 156-242, 263).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uur_week_inbox` | `migraties/1201-uren-opmerking.sql:5` |
| `learning.inlevering_inbox` | `migraties/1105-inbox-breed.sql:34` |
| `learning.extra_inbox` | `migraties/1105-inbox-breed.sql:50` |
| `learning.nieuws_inbox` | `migraties/1105-inbox-breed.sql:65` |
| `projectstap_wacht_inbox` | `migraties/1254-inbox-taak-open.sql:14` |
| `werkitem_wacht_inbox` | `migraties/1105-inbox-breed.sql:86` |
| `werkrelatie_inbox` | `migraties/1105-inbox-breed.sql:97` |
| `inbox_leider`, `inbox_vandaag` | `migraties/1105-inbox-breed.sql:75-76` |
