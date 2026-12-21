# VND-09 Wie het doet

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een zaak op Open bepaalt de code eerst de soort zaak, dan wie daarbij past en dan wie van hen, met één zin uit feiten. Zonder feit geen kandidaat en geen knop.
- **Stand in v1:** aan, regel zonder AI (`vandaag/wie.mjs:1-6`).
- **Wie:** de eigenaar.
- **Schermen:** het veld `naar` op een rij, gebruikt door het startscherm en de chat (`vandaag/open.mjs:328-340`).
- **Routes, functie of taak:** `zaakVan` (`vandaag/wie.mjs:63`), `soortVan` (`vandaag/wie.mjs:73`), `feitenVan` (`vandaag/wie.mjs:152`), `wieVan` (`vandaag/wie.mjs:188`), `nietPassend` (`vandaag/wie.mjs:231`), `leesWie` (`vandaag/wie.mjs:243`), `leesGesprekken` (`vandaag/wie.mjs:291`), `alleenCc` (`vandaag/wie.mjs:281`).
- **Regels:**
  - De soort: privé, reis, team, collega, strategie, hr, sales, factuur, betalen, content, training, inkoop, dev, techniek; harde signalen (weging, domein van de todo, afzenderdomein) gaan voor woorden (`vandaag/wie.mjs:73-96`).
  - Per soort wie past, met een vaste voorkeur (`vandaag/wie.mjs:26-36`). Volgorde: wie er al op zit, klantkennis (vanaf twee tickets of tien uur), voorkeur, werkdruk, eerdere keuzes van de eigenaar (`vandaag/wie.mjs:179`, `vandaag/wie.mjs:209`).
  - Hooguit twee kandidaten; de tweede alleen met een eigen band met de zaak (`vandaag/wie.mjs:210-223`).
  - Geen kandidaat voor een mail die niet gewogen of privé is, of voor een reis (`vandaag/open.mjs:332-340`).
  - De feiten: actieve klanten, uren van de laatste 365 dagen, uren per week, de keuzes uit `kantoor_bericht`, tickets op naam (`vandaag/wie.mjs:246-258`); 10 minuten in het geheugen (`vandaag/wie.mjs:242-244`).
  - Namen van collega's, hun rollen en maildomeinen van externe partijen staan hard in de code (`vandaag/wie.mjs:15-19`, `vandaag/wie.mjs:26-36`, `vandaag/wie.mjs:59-60`, `vandaag/wie.mjs:105-115`, namen niet overgenomen).
- **Gegevens:** leest `klant`, `uur`, `gebruiker`, `project`, `kantoor_bericht`, `mail_threads`, `mail_messages`, `mail_weging`, `mailboxes`.
- **Toets:** `vandaag/toets.mjs:1126`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PAST`, `SOORT_NAAM`, `ROL`, `W`, `DOMEIN` | `vandaag/wie.mjs:26-60` |
| `wieVan`, `nietPassend` | `vandaag/wie.mjs:188-236` |
| `leesWie`, `leesGesprekken` | `vandaag/wie.mjs:243-319` |
