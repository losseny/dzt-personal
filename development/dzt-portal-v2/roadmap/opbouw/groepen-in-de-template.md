# Opbouw: groepen in de algemene template

> **Status:** gebouwd; staat in `main` van `~/Projects/templates/nestjs-api` (commit `32d8db2`), samengevoegd op 22 december 2026 na akkoord van Losseny: *"merge maar"*
> **Bijgewerkt tot:** 22 december 2026

**Hoort bij:** [opbouw.md](opbouw.md).

**Waarom dit bestand bestaat:** Losseny, 22 december 2026: *"de modules hebben niet de juiste structuur"* en *"nee de modules van de template
wijkt af van dzt portal v2"*. Claude had de template plat gehouden. Dat vervalt: de template volgt nu de indeling van het portaal.

| Onderwerp | Nu, in beide projecten |
|---|---|
| Modules | `modules/<groep>/<module>`, zoals `identity/users` en `shared/remote-documents` |
| Entiteiten | `database/entities/<groep>` |
| Database | een schema per groep |
| Nieuwe module | `npm run new:module -- <groep> <modules> <entiteit>` |

De generator en de test op de grenzen zijn in beide projecten gelijk. De bestaande migraties van de template zijn aangepast; een lokale
database van de template moet opnieuw beginnen.
