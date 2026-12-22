# Entiteiten: meldingen en instellingen

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `Notification` | een melding voor een persoon: titel, waar hij heen gaat, gelezen of niet | `User` | `inbox` | |
| `PushDevice` | een telefoon of browser die pushberichten krijgt | `User` | `push_toestel` | regel 4 |
| `CompanyProfile` | naam, adres, KvK, btw-nummer en IBAN van DZT | niets | `instelling` (sleutel `bedrijf`) | regel 2 |
| `FeatureFlag` | een onderdeel dat aan of uit staat | niets | `feature_flag` | regel 4 |

- Het versturen van een pushbericht is techniek en zit in `infrastructure`. Een module maakt alleen een `Notification`.
- In v1 maken triggers in de database de meldingen. In v2 doet de service van de module dat, zodat de regel op een plek te lezen is.
- `instelling` is in v1 een verzameltabel waar veel mappen uit lezen. Die komt niet terug: een instelling hoort bij de groep waar hij over gaat.
- `bedrijf_gegeven` (registraties, contracten en adviseurs per rubriek) is iets anders dan `CompanyProfile` en wordt uitgewerkt bij Geld.
