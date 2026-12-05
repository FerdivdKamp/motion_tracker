# Motion tracker

MicroPython-prototype voor de LilyGO T-HMI V1.2 en de HLK-LD2450. De echte sensor is standaard actief; demonstratiegegevens worden alleen na expliciete configuratie gebruikt en krijgen het label DEMO.

De code en tests staan in `src/` en `tests/`. Begin bij [installatie](docs/software/installation.md), [instellingen](docs/software/configuration.md) en [hardware](docs/hardware/index.html). De displayintegratie en timing moeten nog op het echte bord worden getest; er is nog geen firmware geflasht.

Pc-tests: `python -m unittest discover -s tests -v`.

Een passieve piëzo aansluiten en testen: [buzzer op het breadboard](docs/hardware/buzzer.md).

Ideeën voor later staan in [TODO.md](TODO.md).
