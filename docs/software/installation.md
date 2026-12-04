# Installatie

De firmware is met toestemming geflasht en de demobestanden zijn op de LilyGO gezet. Een volledige flashbackup staat in `backups/`; terugzetten is nog niet getest. De schermdemo draait voor een eerste zichtbare controle. Laat de radar niet via TX/RX actief communiceren met een uitgeschakelde LilyGO; koppel voor firmwarewerk zo nodig beide USB-bronnen los en laat signaallijnen los.

## Driverkeuze

[thmi_py](https://github.com/russhughes/thmi_py) is een Python-driver voor dit bord, zonder zelfgebouwde firmware, maar de auteur noemt hem langzaam en in ontwikkeling. [s3lcd](https://github.com/russhughes/s3lcd) gebruikt een C-driver en DMA en levert T-HMI-configuratie; dit past beter bij animatie. Daarom is de code op s3lcd gericht. Deze keuze vereist **aangepaste firmware** met s3lcd ingebouwd, geen gewone standaard-MicroPythonfirmware. De upstream README noemt MicroPython 1.20.0, maar de daadwerkelijk op dit bord gestarte firmware meldt **MicroPython v1.22.2-dirty (2024-02-21)**. De uitvoerbare firmware is leidend; de ESP-IDF-versie is nog niet op het bord vastgesteld.

De door upstream voor T-HMI genoemde firmwarevariant is [GENERIC_S3_OCT_16M/firmware.bin](https://github.com/russhughes/s3lcd/tree/f254daf512a6ae7c36d3361540a2b90ad36a078b/firmware/GENERIC_S3_OCT_16M), voor 16 MB flash en octale PSRAM. De upstream firmware-README heeft een naamtypefout in zijn kop; volg de mapnaam. De firmware en T-HMI-configuratie zijn opgehaald van commit `f254daf512a6ae7c36d3361540a2b90ad36a078b`. De firmware staat lokaal in `.tools/s3lcd-firmware.bin` met SHA-256 `9e9007772c9ffe91053ff88800aaa3822069fb8472d8638c97d8fa7005916573`. Esptool controleerde de ESP32-S3-header en de interne hash. De werking op dit bord is nog niet getest.

## Voorbereiden

1. De originele bijbehorende T-HMI-configuratie staat nu in `src/tft_config.py`; de aanroep `config(1)` kiest volgens die configuratie de liggende stand. De benodigde `vga1_8x8`-naam is in de firmware gevonden; daadwerkelijk importeren blijft een bordtest.
2. Gebruik een geschikte MicroPython-flashmethode en controleer poort, firmwarebestand en adres aan de hand van de upstream instructies. Wis of overschrijf geen bestaande firmware zonder eerst een backup te maken.
3. Kopieer **de inhoud van** `src/` naar de root van het MicroPython-bestandssysteem, met submappen `radar`, `app` en `display`. Kopieer ook upstream `tft_config.py` naar de root. `main.py` start automatisch na reset. `vga1_8x8` wordt door de gekozen firmware verwacht; controleer dat deze fontmodule beschikbaar is.
4. Open USB-REPL en controleer foutmeldingen. Zet tijdelijk `DEMO = True` in `config.py` om display en simulator zonder radar te testen. Het scherm moet DEMO tonen. Schakel daarna uit, herstel radarbedrading en zet DEMO weer op False.

Er is bewust nog geen automatisch flashscript: de aangesloten apparatuur en seriele poort zijn niet vastgesteld. Voor een concrete begeleide installatie en verificatie volgt fase 3.
