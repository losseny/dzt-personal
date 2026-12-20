# Rechten per rol

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Uit de migraties: rijen `('rol', 'permissie')` in `INSERT INTO rol_permissie`. Gebruik in code: de naam van de permissie tussen enkele aanhalingstekens. Een kruis betekent: ooit met een losse rij toegekend. Rechten die met `INSERT ... SELECT` zijn gekopieerd of later met `DELETE` of `UPDATE` zijn veranderd, ziet het script niet; die migraties staan onderaan. De stand in productie is hier dus `[onbekend]`.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Aantal permissies: **39**. Rollen met een losse rij: admin, finance, manager, medewerker, stagiair, techlead.

| Permissie | admin | finance | manager | medewerker | stagiair | techlead | Modules in code |
|---|---|---|---|---|---|---|---|
| `amex.import` | x | x |  |  |  |  | (root) |
| `audit.lezen` | x | x |  |  |  | x | (root) |
| `bank.import` | x | x |  |  |  |  | (root), sales |
| `beheer.accounts` | x |  |  |  |  | x | (root), urenmcp |
| `beheer.bedrijf` | x |  |  |  |  | x | (root) |
| `beheer.stamdata` | x |  |  |  |  | x | (root), klanten, urenmcp, werk |
| `cc.eigenaar` | x |  |  |  |  |  | (root), amex, bedrijf, beveiliging, care, dag, declaraties, deel, fit, huisstijl, kantoor, ketens, klanten, klantportaal, klus, licentie, mail, oplevering, opvolgen, orders, pakbon, portaal, salesdb, scherm, sectie, triage, urenmcp, vandaag, volgende, voortgang, vraagdzt, webofferte, werk, zoek |
| `deal.lezen` | x | x | x |  |  | x | (root), klanten, salesdb |
| `deal.schrijven` | x |  |  |  |  |  | klanten, salesdb |
| `decl.eigen` |  |  |  |  |  | x | (root), urenapp |
| `factuur.betaling` | x | x |  |  |  |  | (root), inkoop, sales |
| `factuur.lezen` | x | x |  |  |  |  | (root), inkoop, klanten, sales, werk, zoek |
| `factuur.overdracht` | x | x |  |  |  |  | (root), sales |
| `factuur.schrijven` | x |  |  |  |  |  | (root), sales |
| `factuur.uitgeven` | x |  |  |  |  |  | (root), sales |
| `geld.lezen` | x | x |  |  |  |  | (root), sales |
| `koppeling.beheer` | x |  |  |  |  | x | (root), klanten |
| `learning.leren` |  |  |  |  | x |  | (root), urenapp |
| `mail.beheer` | x |  |  |  |  | x | (root), mail |
| `mail.gebruiken` |  |  |  |  |  | x | (root), klanten, werk, zoek |
| `nieuws.schrijven` |  |  |  |  |  | x | team |
| `notitie.schrijven` |  |  |  |  |  | x | (root), mail, urenmcp, werk, zoek |
| `offerte.lezen` | x | x | x |  |  | x | (root), kantoor, klanten, opvolgen, portaal, werk, zoek |
| `offerte.schrijven` | x |  |  |  |  | x | (root), kantoor, sales, urenmcp, webofferte |
| `product.lezen` | x | x |  |  |  | x | (root), urenmcp |
| `product.schrijven` | x |  |  |  |  |  | (root) |
| `rapport.alle` | x | x | x |  |  | x | (root), klanten |
| `rit.eigen` |  |  |  |  | x | x | (root), ritten, urenapp |
| `rit.export` | x | x |  |  |  |  | (root), ritten |
| `rit.overzicht` |  |  |  |  |  | x | (root), ritten, sectie, urenapp |
| `tarief.lezen` | x | x |  |  |  |  | (root), kantoor, ritten, sales |
| `tarief.schrijven` | x |  |  |  |  |  | (root) |
| `uur.alle.lezen` | x | x | x |  |  | x | (root), mail, urenapp |
| `uur.alle.schrijven` | x |  |  |  |  | x | (root), urenapp |
| `uur.eigen` | x |  | x | x | x | x | (root), portaal, sectie, urenapp, urenmcp |
| `uur.goedkeuren` | x |  | x |  |  | x | (root), ritten, sales |
| `werk.beheren` | x |  | x |  |  | x | werk |
| `werk.eigen` |  |  |  |  | x |  | (root), klanten, ontvangst, portaal, sectie, urenapp, urenmcp, vandaag, verslag, werk, zoek |
| `werk.gebruiken` | x |  | x | x |  | x | (root), beveiliging, docmap, documenten, eigentodo, inkooporder, kantoorscherm, klanten, klantportaal, learning, mail, ontvangst, oplevering, pakbon, portaal, scope, sectie, urenapp, urenmcp, vandaag, verslag, voortgang, vraagdzt, webofferte, werk, zoek |

## Migraties die `rol_permissie` raken (28)

- `003-identiteit-en-rechten.sql`
- `007-rechten-runtime-rol.sql`
- `009-uren-week.sql`
- `011-facturen.sql`
- `013-producten.sql`
- `015-factuur-mail-betaling.sql`
- `016-ritten.sql` (kopieert, wijzigt of verwijdert rechten)
- `017-ritten-export-factuur-amex.sql`
- `018-toegang-per-persoon.sql` (kopieert, wijzigt of verwijdert rechten)
- `019-declaraties.sql` (kopieert, wijzigt of verwijdert rechten)
- `020-notities.sql` (kopieert, wijzigt of verwijdert rechten)
- `021-bank-en-geld.sql`
- `105-mail-v1.sql`
- `201-kantoor.sql`
- `951-scherm.sql`
- `961-learning.sql`
- `991-stagiair-uren.sql`
- `996-urenapp.sql`
- `1014-rollen-team.sql` (kopieert, wijzigt of verwijdert rechten)
- `1015-nieuws-doel.sql`
- `1020-werk.sql`
- `1022-techlead-werk.sql` (kopieert, wijzigt of verwijdert rechten)
- `1120-werk-labels.sql`
- `1139-partner.sql`
- `1160-marketing.sql`
- `1189-klantportaal.sql`
- `1291-amex-maand.sql` (kopieert, wijzigt of verwijdert rechten)
- `1560-techlead-rechten.sql`
