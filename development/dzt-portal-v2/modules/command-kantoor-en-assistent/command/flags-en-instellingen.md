# Command: flags en instellingen

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen en schakelaars

Command leest geen schakelaar uit de database zelf. De server zet velden op `/api/ik` die het menu en Alles gebruiken:

| Veld op `/api/ik` | Wat het aan of uit zet | Vindplaats |
|---|---|---|
| `watchtower` | Menu-item en kaart Team | `app.js:240`, `app.js:551` |
| `opvolgen` | Menu-item, kaart en teller Opvolgen | `app.js:245`, `app.js:342`, `app.js:540` |
| `fit`, `groei` | Fit 2027 en Groei; volgens het commentaar zet de server ze alleen voor de eigenaar met de schakelaars `cc.fit` en `cc.groei` | `app.js:250-251` (commentaar; server niet gelezen `[onbekend]`) |
| `financien` | Financiën (met `cc.financien` volgens het commentaar) | `app.js:252-253` |
| `offboarding` | Offboarding en zijn teller | `app.js:254-255`, `app.js:346` |
| `learning` | Learning | `app.js:256-258` |
| `marketing`, `content` | Kaarten Marketing en Content in Alles | `app.js:542`, `app.js:563` |
| `schrijver` | Linear-triage weg als `schrijver` `portaal` is | `app.js:549`, `app.js:3135` |
| `sessie` | Uitloggen; blijven op app. | `app.js:134`, `app.js:321` |

In de pagina zelf:

| Sleutel | Wat | Beginwaarde | Vindplaats |
|---|---|---|---|
| `globalThis.GEEN_CHAT` | Het vrije gesprek met Chief, snelle vragen, Praat, Notities, Maak todo's en Vraag Chief uit beeld | `true` | `app.js:84` |
| `localStorage` `dzt-portaal` | Command gedraagt zich als op het portaal | niet gezet | `app.js:111` |

## Vaste grenzen en tijden in de code

| Wat | Waarde | Vindplaats |
|---|---|---|
| Time-out van een verzoek | 10 s (`GET`), 20 s (rest) | `app.js:179` |
| Laadsignaal | na 150 ms | `app.js:396` |
| Tellers | hooguit eens per 5 minuten | `app.js:350` |
| Thema | licht 07:00-19:00; opnieuw elke 5 minuten | `app.js:90`, `app.js:95` |
| Kopie telt | 14 dagen (`HOUDBAAR`) | `app.js:5147` |
| `uitKopie` | hooguit 12 uur oud | `app.js:5151` |
| Klaarzetten | eens per 10 minuten, niet in de eerste 8 s, overslaan onder 60 s | `app.js:5298`, `app.js:5301`, `app.js:5304` |
| Details klaarzetten | 25 offertes, 25 facturen | `app.js:5310` |
| Notities klaarzetten | 8 klanten, 30 notities | `app.js:5326-5328` |
| Mail klaarzetten | 25 per map, 80 gesprekken, 20 concepten | `app.js:5348`, `app.js:5352-5353` |
| Synchroniseren | elke 30 s zolang iets wacht of niet online | `app.js:6447` |
| Pogingen bij serverfout | opnieuw tot de vijfde, dan Niet verwerkt | `app.js:6385` |
| Startscherm verversen | elke 60 s, zichtbaar en blad dicht | `app.js:7627` |
| Bundel | geldt 30 minuten | `app.js:7313` |
| Veeg | 5 s Ongedaan | `app.js:7473-7477` |
| Concept klaarzetten | 30 keer per 4 s kijken | `app.js:7458-7459` |
| Net binnen | hooguit eens per 10 minuten | `app.js:7518` |
| Rust op het startscherm | 17:30 tot 07:00 | `app.js:7350` |
| In de auto | vervalt na 3 uur | `app.js:7093` |
| Ik vertrek onthouden | hooguit 10 reisblokken | `app.js:7089` |
| Ingeklapte momentkaarten | hooguit 20 | `app.js:7272` |
| Bronnen van het moment | dag 10, reis 5, denktank 30, fit 5 minuten | `app.js:6978` |
| Voorstellen per moment | `MAX` per moment, anders 3 | `jedag.js:185`, `app.js:7526` |
| Misschien vergeten | 3 in beeld | `jedag.js:19-20`, `jedag.js:52` |
| Verversen onderweg | rit 1 of 2 minuten; afstand 1 minuut; naar huis 1 of 5 minuten; 5 s speling | `jedag.js:787-792` |
| Marge voor parkeren en aanmelden | 15 minuten (standaard) | `jedag.js:261` |
| Krap of botst | minder dan 15 minuten | `jedag.js:262-263` |
| Meeting | 10 minuten vooraf; tot 2 uur na afloop | `jedag.js:332`, `jedag.js:338` |
| File tonen | vanaf 5 minuten (dagplan), vanaf 3 minuten (naar huis, autostand) | `jedag.js:208`, `jedag.js:244`, `app.js:7204` |
| Let-op in de autostand | receptiezin hooguit 34 tekens, hooguit twee delen | `jedag.js:755`, `jedag.js:770` |
| Servicewerker | klok 3000 ms op `/`; cache `dzt-schil-18` | `sw.js:78`, `sw.js:11` |
| Push | hooguit twee knoppen | `sw.js:105` |
| Breekpunt lade | 1081 px | `app.js:364` |

## Op het toestel

Zie [gegevens](gegevens.md) (IndexedDB, Cache Storage en `localStorage`).
