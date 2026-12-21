# Afbakening: Uren en reizen

> **Status:** besloten (Losseny, 21 december 2026: *"offboarding gaat mee en voor de rest is het goed."*); het voorstel is van Claude

**Hoort bij:** [afbakening.md](afbakening.md). De cijfers komen uit de ontleding van v1; "Knelpunten" uit [../knelpunten-v1/knelpunten-v1.md](../knelpunten-v1/knelpunten-v1.md).

| Module | Functionaliteiten | Knelpunten | Gaat mee? | Portaal | Kernmodule | Waarom |
|---|---|---|---|---|---|---|
| [declaraties](../../v1/modules/uren-en-reizen/declaraties/declaraties.md) | 24 | 15 | ja, zoals het is | algemeen | nee | Bonnen en het akkoord erop. |
| [harvest-en-overstap](../../v1/modules/uren-en-reizen/harvest-en-overstap/harvest-en-overstap.md) | 19 | 13 | niet | algemeen | nee | De import uit Harvest is volgens de code op 28 november 2026 voor het laatst gedraaid en Harvest is afgekoppeld. Twijfelgeval: de import zelf vervalt, het archief niet. Besloten: de import en de koppeling vervallen; de gegevens uit Harvest verhuizen mee en blijven leesbaar. |
| [payroll](../../v1/modules/uren-en-reizen/payroll/payroll.md) | 14 | 12 | ja, zoals het is | algemeen | nee | Uren naar het salarisbureau. |
| [ritten-en-reiskosten](../../v1/modules/uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md) | 31 | 20 | ja, zoals het is | algemeen | nee | Hangt aan Uren (het reisuur bij een klantuur). |
| [uren](../../v1/modules/uren-en-reizen/uren/uren.md) | 46 | 18 | ja, maar anders | algemeen | ja | De eerste module van v1 en dagelijks in gebruik. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. |
| [uren-mcp](../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md) | 68 | 19 | ja, maar anders | de kern eronder | ja | De 68 tools waarmee Claude voor het team in het portaal werkt. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7). |
| [verlof](../../v1/modules/uren-en-reizen/verlof/verlof.md) | 16 | 15 | ja, zoals het is | algemeen | nee | In v1 achter een flag gebouwd op 19 december 2026; of het aan staat is onbekend. |
