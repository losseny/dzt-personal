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

## Nog te bepalen

- Waar de rollen worden beheerd. De code leest ze nu uit het token van de inlogdienst. Staan ze in `UserRole`, dan moet de code ze daar lezen.
- Wachtwoorden, passkeys en sessies horen bij de inlogdienst. Welke dat wordt is uitgesteld, zie [../../inloggen.md](../../inloggen.md).
