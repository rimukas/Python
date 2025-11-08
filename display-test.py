# display-test.py
# Paprastas testas Pirate Audio / ST7789 ekranui
# Prieš paleidžiant, aktyvuok venv: source venv/bin/activate
import time
import random
from PIL import Image, ImageDraw, ImageFont
import ST7789 as ST7789
import RPi.GPIO as GPIO

# GPIO pinai (priklausomai nuo tavo Pirate Audio versijos, gali reikėti pakoreguoti)
DC = 25
RST = 27
BACKLIGHT = 24

# Reset (padeda, jei ekranas įstringa)
GPIO.setmode(GPIO.BCM)
GPIO.setup(RST, GPIO.OUT)
GPIO.output(RST, GPIO.LOW)
time.sleep(0.1)
GPIO.output(RST, GPIO.HIGH)
time.sleep(0.1)

# Inicializuojame ekraną
disp = ST7789.ST7789(
    height=240,
    width=240,
    rotation=90,
    port=0,
    cs=0,
    dc=DC,
    backlight=BACKLIGHT,
    spi_speed_hz=80_000_000
)

disp.begin()

# Pusiau greitas helper nupiešti spalvotą ekraną
def fill_color(r, g, b, text=None):
    img = Image.new('RGB', (disp.width, disp.height), (r, g, b))
    if text:
        draw = ImageDraw.Draw(img)
        try:
            f = ImageFont.load_default()
        except Exception:
            f = None
        w, h = draw.textsize(text, font=f)
        draw.text(((disp.width-w)/2, (disp.height-h)/2), text, font=f, fill=(255,255,255))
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
    for r,g,b,label in colors:
        fill_color(r,g,b,label)
        time.sleep(1.0)

    # Jei spalvos ok — parodome gradientą arba atsitiktinius taškus
    img = Image.new('RGB', (disp.width, disp.height))
    draw = ImageDraw.Draw(img)
    for y in range(disp.height):
        for x in range(disp.width):
            # gradientas pagal x, y
            draw.point((x, y), (int(x*255/disp.width), int(y*255/disp.height), int((x+y)*128/(disp.width+disp.height))))
    disp.display(img)
    time.sleep(2.0)

    # Paskutinis — atsitiktiniai spalvoti taškai (jei matosi "sniegas", čia turėtų būti ryškus skirtumas)
    img = Image.new('RGB', (disp.width, disp.height))
    draw = ImageDraw.Draw(img)
    for i in range(2000):
        x = random.randrange(0, disp.width)
        y = random.randrange(0, disp.height)
        draw.point((x,y), (random.randrange(256), random.randrange(256), random.randrange(256)))
    disp.display(img)
    time.sleep(5.0)

    fill_color(0,0,0,"DONE")
    time.sleep(1.0)

except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()