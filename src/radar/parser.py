"""HLK-LD2450 periodic reports, Hi-Link manual V1.00 section 6."""
HEADER = b'\xaa\xff\x03\x00'
FOOTER = b'\x55\xcc'
TARGET_BYTES = 8
FRAME_BYTES = 30


def signed_word(lo, hi):
    value = lo | (hi << 8)
    magnitude = value & 0x7fff
    return magnitude if value & 0x8000 else -magnitude


def decode_frame(frame):
    if len(frame) != FRAME_BYTES or frame[:4] != HEADER or frame[-2:] != FOOTER:
        raise ValueError('invalid report frame')
    targets = []
    for slot in range(3):
        chunk = frame[4 + slot * TARGET_BYTES:4 + (slot + 1) * TARGET_BYTES]
        if not any(chunk):
            continue
        targets.append({'slot': slot, 'x': signed_word(chunk[0], chunk[1]),
                        'y': signed_word(chunk[2], chunk[3]),
                        'speed': signed_word(chunk[4], chunk[5]),
                        'resolution': chunk[6] | chunk[7] << 8})
    return targets


class Parser:
    def __init__(self):
        self.buffer = bytearray()
        self.frames = 0
        self.errors = 0
        self.discarded = 0

    def feed(self, data):
        self.buffer.extend(data)
        reports = []
        while True:
            pos = self.buffer.find(HEADER)
            if pos < 0:
                # Keep only a suffix that can still become a header.
                keep = 0
                for n in range(1, min(len(self.buffer), len(HEADER)-1) + 1):
                    if self.buffer[-n:] == HEADER[:n]:
                        keep = n
                drop = len(self.buffer) - keep
                if drop:
                    self.discarded += drop
                    self.buffer = self.buffer[drop:]
                break
            if pos:
                self.discarded += pos
                self.buffer = self.buffer[pos:]
            if len(self.buffer) < FRAME_BYTES:
                break
            if self.buffer[FRAME_BYTES-2:FRAME_BYTES] != FOOTER:
                self.errors += 1
                self.buffer = self.buffer[1:]
                continue
            reports.append(decode_frame(self.buffer[:FRAME_BYTES]))
            self.frames += 1
            self.buffer = self.buffer[FRAME_BYTES:]
        return reports
