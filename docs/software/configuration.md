# Configuratie

Wijzig `src/config.py` voor het kopieren naar het bord. `UART_RX = 18` is verbonden met radar TX; `UART_TX = 17` met radar RX. De baudrate is 256000, 8N1. `RANGE_MM` staat standaard op 6000, `FOV_DEGREES` op 60. `DEMO` staat standaard uit. Met `DEBUG = True` worden status en fouttellers op de REPL getoond. De sweep is alleen een visueel effect. Het ingestelde bereik verandert de radardetectie niet.

`FRAME_TIMEOUT_MS` bepaalt wanneer WAIT verschijnt; `FADE_MS` de bewaartijd van een laatste positie, en `FILTER_ALPHA` de mate van afvlakking. De vorm en schaal van het scherm zijn 320 bij 240 pixels. Touch en runtime-bereikkeuze zijn nog niet geimplementeerd.
