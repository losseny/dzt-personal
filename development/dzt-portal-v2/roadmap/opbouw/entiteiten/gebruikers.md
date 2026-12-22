# Entiteiten: gebruikers

> **Status:** voorstel van Claude, 22 december 2026. Besloten door Losseny, zelfde dag: *"meerdere rollen"* per persoon.

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `User` | naam, e-mail, actief, koppeling met de inlogdienst | niets | `gebruiker` | |
| `UserRole` | welke rol iemand heeft | `User` | `gebruiker.rol` | besloten: iemand kan meer rollen hebben |
| `CustomerUser` | een contactpersoon die inlogt in Mijn DZT | `User`, `Contact` | `klant_toegang`, `klant_login` | een klant krijgt zo nooit rechten van een collega |
| `ServiceAccount` | een agent of een Neryx-box, met een eigen rol | (`CustomerLocation`) | `neryx_box`, `mcp_limiet` | regel 1: geen mens, andere manier van inloggen |

`Employee` staat bij [personeel.md](personeel.md): een partner heeft een account, maar geen dienstverband.

## Regels

- Wat een rol mag staat in de code, op één plek (`src/auth/permissions.ts`).
- Losse uitzonderingen per persoon (`gebruiker_uit` in v1) vervallen (voorstel Claude, bij de vraag waarop Losseny koos).

## `User` staat al in code

Besloten door Losseny op 22 december 2026: *"in plaats van notes wil ik dat je user als default odule maakt zoals temp dat ook doet"*. `users` vervangt daarom de voorbeeldmodule `notes`, in het portaal en in de algemene template. Dit is de eerste tabel uit dit schema die in code staat. De invulling hieronder is een voorstel van Claude:

| Onderdeel | Hoe |
|---|---|
| Groep | `identity`: de map in de code en het databaseschema, dus `identity.user`. Voorstel van Claude, akkoord van Losseny op 22 december 2026, omdat `users/users` verwarrend was |
| Velden | `authId`, `email`, `firstName`, `lastName` |
| `authId` | de koppeling met de inlogdienst (de `sub` uit het token); leeg zolang iemand geen account heeft |
| Uniek | e-mail en `authId`, alleen onder gebruikers die niet verwijderd zijn |
| Eigen gegevens | `GET /v1/users/me` |
| Rechten portaal | een medewerker ziet alle gebruikers en wijzigt alleen de eigen naam; de rest doet een admin |
| Rechten template | een gewone gebruiker ziet alleen zichzelf |

Het veld "actief" staat er nog niet in: de code controleert dat bij het inloggen nog niet, dus het zou niets tegenhouden.

## Nog te bepalen

- Waar de rollen worden beheerd. De code leest ze nu uit het token van de inlogdienst. Staan ze in `UserRole`, dan moet de code ze daar lezen.
- Wachtwoorden, passkeys en sessies horen bij de inlogdienst. Welke dat wordt is uitgesteld, zie [../../inloggen.md](../../inloggen.md).
