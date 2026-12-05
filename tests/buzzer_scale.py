"""Eenmalige hardwaretest voor een passieve piezo op GPIO16 (MicroPython)."""

from machine import Pin, PWM
from time import sleep_ms

BUZZER_PIN = 16
NOTES = (262, 294, 330, 349, 392, 440, 494, 523)


def main():
    buzzer = PWM(Pin(BUZZER_PIN), freq=NOTES[0], duty_u16=0)
    try:
        for frequency in NOTES + tuple(reversed(NOTES[:-1])):
            buzzer.freq(frequency)
            buzzer.duty_u16(32768)
            sleep_ms(150)
            buzzer.duty_u16(0)
            sleep_ms(40)
    finally:
        buzzer.duty_u16(0)
        buzzer.deinit()
        Pin(BUZZER_PIN, Pin.OUT, value=0)


main()
