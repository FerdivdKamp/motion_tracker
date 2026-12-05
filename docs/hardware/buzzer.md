# Passieve buzzer op het breadboard

Deze eerste test is bedoeld voor een **losse passieve piëzo-buzzer met twee aansluitingen**. Het exacte onderdeel is nog onbekend. Controleer het typenummer of de specificaties: een magnetische buzzer, luidspreker of module met extra elektronica kan meer stroom nodig hebben en vraagt mogelijk een transistor en andere bedrading. Sluit zo'n onderdeel, of een onderdeel waarvan het type onbekend is, niet volgens dit schema aan; zoek eerst de specificaties op. Een actieve buzzer produceert doorgaans maar één toonhoogte.

## Aansluiten

Benodigd: Grove-adapter, breadboard, jumpers en een weerstand van **1 kΩ** (bruin-zwart-rood-goud). De weerstand beperkt de stroom en kan het geluid zachter maken. Gebruik geen 5 V voor deze aansluiting.

1. Koppel beide USB-voedingen los. Neem de **onderste Grove-connector**, op de T-HMI gemarkeerd met IO16 en IO15. Meet met de multimeter welke adapterdraden bij IO16 en GND horen; ga niet uit van kleuren. Zie de [pinout](pinout.md).
2. Steek de twee buzzerpootjes in twee verschillende, niet onderling verbonden breadboardrijen. Verbind IO16 met één uiteinde van de 1 kΩ-weerstand. Verbind het andere uiteinde met de rij van de plus van de buzzer.
3. Verbind de rij van de min van de buzzer met de GND-draad van dezelfde Grove-connector. Heeft de piëzo geen polariteitsmarkering, dan maakt de richting voor deze test niet uit. Laat IO15 en VDD3 los en geïsoleerd.
4. Controleer dat de weerstand daadwerkelijk **in serie** staat en dat plus en min niet in dezelfde verbonden rij zitten. Controleer de aansluitingen spanningsloos; sluit daarna alleen de T-HMI via USB aan.

```text
T-HMI onderste Grove IO16 ── 1 kΩ ── buzzer +
T-HMI onderste Grove GND  ────────── buzzer −
```

De radar gebruikt de middelste Grove-connector met IO18/IO17. IO16 is een voorstel voor deze test; controleer dat er geen andere toepassing op IO16 actief is. De [LilyGO-pintoewijzingen](https://github.com/Xinyuan-LilyGO/T-HMI/blob/master/examples/power_on/pins.h) tonen geen gebruik van IO16 door de daarin genoemde bordfuncties, maar vormen geen volledige bevestiging voor elke revisie.

## Test uitvoeren

Het bestand [buzzer_scale.py](../../tests/buzzer_scale.py) is een losse MicroPython-hardwaretest, geen pc-test en geen wijziging aan `main.py`. Open het bestand in bijvoorbeeld Thonny, kies de MicroPython-interpreter voor de aangesloten T-HMI en druk op **Run**. Stop eerst eventueel de draaiende demo met de stopknop, zodat de REPL beschikbaar is. De test speelt eenmaal een korte toonladder omhoog en omlaag en zet de uitgang daarna uit. Draai het bestand opnieuw om het nogmaals te horen. Het hoeft niet als `main.py` op het bord te worden opgeslagen.

De tracker bevat ook piepjes wanneer de uitdijende golf een actuele stip bereikt: dichtbij een hogere toon en verder weg een lagere, tussen 1000 en 1500 Hz. Bij gelijktijdige treffers klinkt de dichtstbijzijnde. De integratie staat op het bord en moet nog met de radar worden getest. De losse toonladdertest hierboven werkt onafhankelijk daarvan.

Hoor je niets, controleer dan eerst spanningsloos de aansluitingen, de waarde van de weerstand, de gekozen Grove-connector en of de buzzer daadwerkelijk een passieve piëzo is. Controleer ook of de REPL een foutmelding toont; de PWM-werking van deze firmware is nog niet op het bord getest. Een zwak geluid kan bij een piëzo en deze serieweerstand normaal zijn.
