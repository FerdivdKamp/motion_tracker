"""MicroPython boot entry point. Copy src contents to the device root."""
import time
from machine import Pin, UART, PWM
import config
from radar.ld2450 import Radar
from radar.simulator import Simulator
from app.tracker import Tracker
from app.buzzer import Buzzer
from display.renderer import Renderer


def main():
    try:
        import tft_config
        import vga1_8x8 as font
        import vga1_16x16 as large_font
        display = tft_config.config(1)
        display.init()
    except Exception as exc:
        print('Display setup failed: install s3lcd and T-HMI tft_config.py:', exc)
        raise
    print('Motion tracker starting; DEMO =', config.DEMO)
    source = (Simulator() if config.DEMO else Radar(UART(
        config.UART_ID, baudrate=config.BAUD, bits=8, parity=None, stop=1,
        rx=Pin(config.UART_RX), tx=Pin(config.UART_TX), timeout=0)))
    tracker = Tracker(config.FADE_MS, config.FILTER_ALPHA, time.ticks_diff)
    renderer = Renderer(display, font, config.RANGE_MM, config.FOV_DEGREES, large_font)
    buzzer = (Buzzer(PWM(Pin(config.BUZZER_PIN), freq=1000, duty_u16=0),
                     time.ticks_diff, config.BUZZER_DURATION_MS, config.RANGE_MM)
              if config.BUZZER_ENABLED else None)
    last_frame = None
    last_draw = time.ticks_ms()
    latest = []
    last_status = None
    while True:
        now = time.ticks_ms()
        if buzzer:
            buzzer.update(now)
        report = source.poll(now)
        if report is not None:
            latest = report
            tracker.update(report, now)
            last_frame = now
        stale = last_frame is None or time.ticks_diff(now, last_frame) > config.FRAME_TIMEOUT_MS
        if time.ticks_diff(now, last_draw) >= config.UPDATE_MS:
            status = 'WAIT' if stale else 'LIVE'
            if status != last_status:
                print('Radar status:', status)
                last_status = status
            errors = 0 if config.DEMO else source.io_errors + source.parser.errors
            hits = renderer.draw(tracker.visible(now), [] if stale else latest, status, config.DEMO, errors)
            if buzzer:
                buzzer.play_hits(hits, time.ticks_ms())
            if config.DEBUG:
                print('status:', status, 'targets:', len(latest), 'errors:', errors)
            last_draw = now
        time.sleep_ms(5)


main()
