# Opbouw: de indeling van de map auth

> **Status:** gebouwd; staat in `main` van `~/Projects/dzt-portal-v2` (commit `c57ec52`) en van `~/Projects/templates/nestjs-api` (commit `ba30d1f`), samengevoegd op 22 december 2026 na akkoord van Losseny: *"merge maar"*
> **Bijgewerkt tot:** 22 december 2026

**Hoort bij:** [opbouw.md](opbouw.md).

**Waarom dit bestand bestaat:** Losseny, 22 december 2026: *"ik wil nog wat structuur geven aan auth folder"*.

## Besloten (22 december 2026)

Voorstel van Claude, akkoord van Losseny: *"akkoord"*. In beide projecten gelijk.

| Map | Wat erin staat |
|---|---|
| `auth/` | alleen `auth.module.ts` en `auth.guard.ts` |
| `auth/authentication/` | wie je bent: het token of de ontwikkelheaders en de gebruiker die daaruit komt |
| `auth/permissions/` | wat je mag: acties, rollen, entiteiten en wat elke rol mag |
| `auth/decorators/` | `@Public`, `@Requires` en `@CurrentUser` |

- Alle rollen staan samen in `role-permissions.ts`, zodat je ze naast elkaar ziet. Wordt dat te lang, dan kan het een bestand per rol worden.
- Geen Passport zoals in `core-service`: er zijn maar twee manieren van aanmelden en één klein bestand is genoeg.
- Het aanmelden met een token had nog geen test en heeft die nu wel.
