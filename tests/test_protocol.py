import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from radar.parser import Parser, decode_frame, HEADER, FOOTER
from radar.ld2450 import Radar
from radar.simulator import Simulator
from app.tracker import Tracker, project
from app.buzzer import Buzzer, frequency_for_distance
from display.renderer import Renderer, WHITE, GRID, SWEEP

# Hi-Link V1.00 section 6 example, remaining two slots are empty.
OFFICIAL = bytes.fromhex('AA FF 03 00 0E 03 B1 86 10 00 40 01 ' + '00 ' * 16 + '55 CC')


def synthetic(count):
    slot = bytes.fromhex('01 80 E8 83 00 80 40 01')
    return HEADER + slot * count + bytes(8 * (3-count)) + FOOTER


class ProtocolTests(unittest.TestCase):
    def test_official_example(self):
        target = decode_frame(OFFICIAL)[0]
        self.assertEqual((target['x'], target['y'], target['speed'], target['resolution']),
                         (-782, 1713, -16, 320))

    def test_counts(self):
        for n in range(4):
            self.assertEqual(len(decode_frame(synthetic(n))), n)

    def test_fragmentation_and_coalescing(self):
        p = Parser()
        self.assertEqual(p.feed(OFFICIAL[:5]), [])
        self.assertEqual(len(p.feed(OFFICIAL[5:] + synthetic(3))), 2)

    def test_corruption_and_recovery(self):
        p = Parser()
        bad = bytearray(synthetic(1)); bad[-1] = 0
        reports = p.feed(b'noise' + bad + synthetic(2))
        self.assertEqual(len(reports[-1]), 2)
        self.assertGreater(p.errors, 0)
        self.assertGreater(p.discarded, 0)

    def test_invalid_length(self):
        for frame in (OFFICIAL[:-1], OFFICIAL+b'X'):
            with self.assertRaises(ValueError):
                decode_frame(frame)

    def test_empty_uart(self):
        class Fake:
            def any(self): return 0
        self.assertIsNone(Radar(Fake()).poll(0))

    def test_simulator_zero_three_and_stationary(self):
        sim = Simulator()
        self.assertEqual(sim.poll(0), [])
        self.assertEqual(len(sim.poll(24000)), 3)
        self.assertEqual(sim.poll(32000)[0]['speed'], 0)


class TrackerTests(unittest.TestCase):
    def test_projection_and_boundaries(self):
        self.assertEqual(project(0, 6000, 6000), (160, 89))
        self.assertIsNone(project(0, 6001, 6000))
        self.assertIsNone(project(5000, 1000, 6000))
        self.assertIsNone(project(0, -1, 6000))
        self.assertLess(project(-1000, 2000, 6000)[0], 160)

    def test_lost_target_fades(self):
        tracker = Tracker(800, .4, lambda a, b: a-b)
        tracker.update([{'slot': 0, 'x': 5, 'y': 10}], 100)
        tracker.update([], 200)
        self.assertEqual(len(tracker.visible(899)), 1)
        self.assertEqual(tracker.visible(901), [])


class DisplayTests(unittest.TestCase):
    def test_sweep_hits_and_wrap(self):
        class FakeDisplay:
            def __getattr__(self, name): return lambda *args: None
        renderer = Renderer(FakeDisplay(), object(), 6000, 60)
        target = {'slot': 0, 'x': 0, 'y': 2000}
        renderer.sweep = 48
        self.assertEqual(renderer.draw([(target, 0)], [target], 'LIVE', False), [2000])
        renderer.sweep = 48
        self.assertEqual(renderer.draw([(target, 0)], [], 'WAIT', False), [])
        renderer.sweep = 156
        near = {'slot': 1, 'x': 0, 'y': 100}
        self.assertEqual(renderer.draw([(near, 0)], [near], 'LIVE', False), [100])

    def test_live_and_demo_render(self):
        class FakeDisplay:
            def __init__(self): self.calls = []
            def __getattr__(self, name):
                return lambda *args: self.calls.append((name, args))
        screen = FakeDisplay()
        renderer = Renderer(screen, object(), 6000, 60)
        target = {'slot': 0, 'x': 0, 'y': 2000}
        renderer.draw([(target, 0)], [target], 'LIVE', False)
        self.assertIn(('fill_rect', (158, 148, 5, 5, WHITE)), screen.calls)
        self.assertTrue(any(name == 'line' and args[-1] == SWEEP for name, args in screen.calls))
        self.assertTrue(any(name == 'show' for name, _ in screen.calls))
        self.assertTrue(any(name == 'text' and 'LIVE' in args for name, args in screen.calls))
        screen.calls.clear()
        renderer.draw([], [], 'WAIT', True)
        self.assertTrue(any(name == 'text' and 'DEMO' in args for name, args in screen.calls))


class BuzzerTests(unittest.TestCase):
    def test_pitch_and_nonblocking_stop(self):
        class FakePWM:
            def __init__(self): self.calls = []
            def duty_u16(self, value): self.calls.append(('duty', value))
            def freq(self, value): self.calls.append(('freq', value))
        pwm = FakePWM()
        buzzer = Buzzer(pwm, lambda a, b: a-b, 100, 6000)
        self.assertEqual(frequency_for_distance(0, 6000), 1500)
        self.assertEqual(frequency_for_distance(6000, 6000), 1000)
        buzzer.play_hits([6000, 3000], 10)
        self.assertIn(('freq', 1250), pwm.calls)
        buzzer.update(109)
        self.assertEqual(pwm.calls[-1], ('duty', 32768))
        buzzer.update(110)
        self.assertEqual(pwm.calls[-1], ('duty', 0))


if __name__ == '__main__':
    unittest.main()
