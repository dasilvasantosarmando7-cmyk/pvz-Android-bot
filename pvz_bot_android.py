"""Experimental on-device PVZ helper. Detection is intentionally conservative and configurable."""
from io import BytesIO
from PIL import Image
import time

_last_sun_tap = 0.0
_sun_guess = 50
_last_plant = 0.0
_started = time.time()

# The current prototype can collect visually obvious yellow sun sprites.
# Board/card coordinates and plant recognition still require per-device tuning.
def step(jpeg_bytes):
    global _last_sun_tap, _sun_guess, _last_plant
    im = Image.open(BytesIO(jpeg_bytes)).convert('RGB')
    w, h = im.size
    px = im.load()
    # Scan sampled pixels for clusters of bright yellow; tap one likely sun at a time.
    # Skip the seed bank area to reduce false detections.
    found = []
    stride = max(4, min(w, h) // 150)
    for y in range(int(h*0.12), int(h*0.94), stride):
        for x in range(int(w*0.06), int(w*0.94), stride):
            r,g,b = px[x,y]
            if r > 205 and g > 165 and b < 115 and r-g < 100:
                found.append((x,y))
    now = time.time()
    if found and now-_last_sun_tap > 1.3:
        # tap the median candidate to avoid scanning/tapping many pixels
        x,y = found[len(found)//2]
        _last_sun_tap=now
        _sun_guess += 25
        return 'TAP:%d,%d' % (x,y)
    # Conservative placeholder planting policy: this build does not guess plant/card
    # identities from a screenshot, so it deliberately avoids placing plants.
    return 'OBSERVE'
