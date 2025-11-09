# display-test.py
# Paprastas testas Pirate Audio / ST7789 ekranui
# Prieš paleidžiant, aktyvuok venv: source venv/bin/activate

import time
import random
from PIL import Image, ImageDraw, ImageFont
import st7789 as st7789

# GPIO pinai (priklausomai nuo tavo Pirate Audio versijos)
DC = 9
RST = 27
BACKLIGHT = 13

# Inicializuojame ekraną
disp = st7789.ST7789(
    height=240,
    width=240,
    rotation=90,
    port=0,
    cs=1,
    dc=DC,
    backlight=BACKLIGHT,
    rst=RST,
    spi_speed_hz=80_000_000
)

disp.begin()

def fill_color(r, g, b, text=None, large=False):
    img = Image.new('RGB', (disp.width, disp.height), (r, g, b))
    if text:
        draw = ImageDraw.Draw(img)
        try:
            if large:
                # Naudojame didelį šriftą (pavyzdžiui, 120 dydžio)
                f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
            else:
                f = ImageFont.load_default()
        except Exception as e:
            print("Nepavyko užkrauti šrifto:", e)
            f = ImageFont.load_default()

        bbox = draw.textbbox((0, 0), text, font=f)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text(((disp.width - w) / 2, (disp.height - h) / 2), text, font=f, fill=(255, 255, 255))
    disp.display(img)

try:
    # Keletas spalvų testui
    colors = [
        (255, 0, 0, "RED"),
        (0, 255, 0, "GREEN"),
        (0, 0, 255, "BLUE"),
        (255, 255, 255, "WHITE"),
        (0, 0, 0, "BLACK")
    ]
    for r, g, b, label in colors:
        fill_color(r, g, b, label)
        time.sleep(1.0)

    # Gradientas
    img = Image.new('RGB', (disp.width, disp.height))
    draw = ImageDraw.Draw(img)
    for y in range(disp.height):
        for x in range(disp.width):
            draw.point((x, y), (
                int(x * 255 / disp.width),
                int(y * 255 / disp.height),
                int((x + y) * 128 / (disp.width + disp.height))
            ))
    disp.display(img)
    time.sleep(2.0)

    # Atsitiktiniai taškai
    img = Image.new('RGB', (disp.width, disp.height))
    draw = ImageDraw.Draw(img)
    for i in range(2000):
        x = random.randrange(0, disp.width)
        y = random.randrange(0, disp.height)
        draw.point((x, y), (
            random.randrange(256),
            random.randrange(256),
            random.randrange(256)
        ))
    disp.display(img)
    time.sleep(5.0)

    # Rodo didelį DONE
    fill_color(0, 0, 0, "DONE", large=True)
    time.sleep(5.0)

except KeyboardInterrupt:
    pass
