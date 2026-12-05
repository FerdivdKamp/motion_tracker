import math
from app.tracker import project

BLACK = 0x0000
GRID = 0x0129
EDGE = 0x02b5
SWEEP_GLOW = 0x0130
SWEEP = 0x3c9f
DIM = 0x0314
BRIGHT = 0x8ddf
WHITE = 0xffff
CX, CY, RADIUS = 160, 203, 158
FADE_MID_MS = 250
FADE_DIM_MS = 550
SWEEP_STEP = 12


class Renderer:
    def __init__(self, display, font, max_range, fov, large_font=None):
        self.display, self.font = display, font
        self.large_font = large_font or font
        self.max_range, self.fov = max_range, fov
        self.sweep = 0
        self.angles = [(math.sin(math.radians(deg)), math.cos(math.radians(deg)))
                       for deg in range(-fov, fov + 1, 4)]
        self.display.fill(BLACK)

    def text(self, value, x, y, color=BRIGHT):
        self.display.text(self.font, value, x, y, color, BLACK)

    def arc(self, radius, color):
        points = [(int(CX + radius * sine), int(CY - radius * cosine))
                  for sine, cosine in self.angles]
        for a, b in zip(points, points[1:]):
            self.display.line(a[0], a[1], b[0], b[1], color)

    def draw(self, tracks, active, status, demo, errors=0):
        d = self.display
        d.fill_rect(0, 0, 320, 240, BLACK)
        for r in (40, 79, 119, RADIUS):
            self.arc(r, GRID)
        for angle in (-self.fov, -30, 0, 30, self.fov):
            radians = math.radians(angle)
            d.line(CX, CY, int(CX + RADIUS * math.sin(radians)),
                   int(CY - RADIUS * math.cos(radians)), GRID)
        previous_sweep = self.sweep
        self.sweep = (self.sweep + SWEEP_STEP) % RADIUS
        active_slots = {target['slot'] for target in active}
        hits = []
        self.arc(max(1, self.sweep - 2), SWEEP_GLOW)
        self.arc(max(1, self.sweep), SWEEP)
        for target, age in tracks:
            pos = project(target['x'], target['y'], self.max_range, RADIUS, CX, CY, self.fov)
            if pos:
                distance = math.sqrt(target['x']**2 + target['y']**2)
                target_radius = distance * RADIUS / self.max_range
                crossed = (previous_sweep < target_radius <= self.sweep if self.sweep > previous_sweep
                           else target_radius > previous_sweep or target_radius <= self.sweep)
                if target['slot'] in active_slots and crossed:
                    hits.append(distance)
                color = WHITE if age < FADE_MID_MS else BRIGHT if age < FADE_DIM_MS else DIM
                d.fill_rect(pos[0] - 3, pos[1] - 3, 7, 7, GRID)
                d.fill_rect(pos[0] - 2, pos[1] - 2, 5, 5, color)
        d.hline(8, 212, 304, EDGE)
        self.text('DEMO' if demo else status, 8, 7, BRIGHT)
        self.text('PWR --', 262, 7, DIM)
        self.text('RNG %dm' % (self.max_range // 1000), 8, 221, BRIGHT)
        if active:
            distance = min(math.sqrt(t['x']**2 + t['y']**2) for t in active) / 1000
            d.text(self.large_font, '%.1fm' % distance, 236, 218, WHITE, BLACK)
        else:
            self.text('NO TARGETS' if status == 'LIVE' or demo else 'NO DATA', 200, 221, BRIGHT)
        # s3lcd draws to an in-memory framebuffer; transfer it to the panel.
        d.show()
        return hits
