"""Draw the 25 November 2026 newspaper front page and save entry.png.

Run once at build time: python3 render_front_page.py
The output is deterministic: same bytes on every run.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
PAPER = (246, 241, 231)
INK = (20, 20, 20)
RULE = (20, 20, 20)
ACCENT = (158, 32, 32)
SEA_TOP = (44, 82, 110)
SEA_BOTTOM = (16, 42, 66)
SKY_TOP = (232, 178, 118)
SKY_BOTTOM = (196, 120, 84)
SUN = (240, 196, 96)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_words(draw, text, font, max_width):
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if current == "" else current + " " + word
        width = draw.textlength(trial, font=font)
        if width <= max_width:
            current = trial
        else:
            if current != "":
                lines.append(current)
            current = word
    if current != "":
        lines.append(current)
    return lines


def draw_centered(draw, y, text, font, fill, width):
    text_width = draw.textlength(text, font=font)
    x = (width - text_width) / 2
    draw.text((x, y), text, font=font, fill=fill)
    return y + font.size + 4


def draw_wrapped(draw, x, y, text, font, fill, max_width, spacing):
    lines = wrap_words(draw, text, font, max_width)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y


def blend(first, second, fraction):
    red = int(first[0] + (second[0] - first[0]) * fraction)
    green = int(first[1] + (second[1] - first[1]) * fraction)
    blue = int(first[2] + (second[2] - first[2]) * fraction)
    return (red, green, blue)


def draw_strait_scene(draw, left, top, width, height):
    horizon = top + int(height * 0.55)
    for row in range(top, horizon):
        fraction = (row - top) / max(1, horizon - top)
        draw.line([(left, row), (left + width, row)], fill=blend(SKY_TOP, SKY_BOTTOM, fraction))
    for row in range(horizon, top + height):
        fraction = (row - horizon) / max(1, top + height - horizon)
        draw.line([(left, row), (left + width, row)], fill=blend(SEA_TOP, SEA_BOTTOM, fraction))
    sun_x = left + int(width * 0.72)
    sun_y = top + int(height * 0.30)
    sun_radius = 34
    draw.ellipse(
        [sun_x - sun_radius, sun_y - sun_radius, sun_x + sun_radius, sun_y + sun_radius],
        fill=SUN,
    )
    ship_x = left + int(width * 0.16)
    ship_y = horizon + 6
    draw.polygon(
        [(ship_x, ship_y), (ship_x + 150, ship_y), (ship_x + 130, ship_y + 22), (ship_x + 20, ship_y + 22)],
        fill=(18, 24, 30),
    )
    draw.rectangle([ship_x + 52, ship_y - 26, ship_x + 66, ship_y], fill=(18, 24, 30))
    drone_x = left + int(width * 0.52)
    drone_y = top + int(height * 0.30)
    draw.polygon(
        [
            (drone_x - 58, drone_y),
            (drone_x - 20, drone_y - 12),
            (drone_x + 34, drone_y - 12),
            (drone_x + 62, drone_y),
            (drone_x + 34, drone_y + 12),
            (drone_x - 20, drone_y + 12),
        ],
        fill=(18, 24, 30),
    )
    draw.polygon(
        [(drone_x - 8, drone_y - 10), (drone_x + 8, drone_y - 10), (drone_x + 2, drone_y - 26), (drone_x - 2, drone_y - 26)],
        fill=(18, 24, 30),
    )
    draw.polygon(
        [(drone_x - 8, drone_y + 10), (drone_x + 8, drone_y + 10), (drone_x + 2, drone_y + 26), (drone_x - 2, drone_y + 26)],
        fill=(18, 24, 30),
    )
    draw.ellipse([drone_x + 44, drone_y - 5, drone_x + 58, drone_y + 5], fill=(18, 24, 30))
    burst_x = left + int(width * 0.44)
    burst_y = top + int(height * 0.38)
    for angle in range(0, 360, 30):
        import math
        end_x = burst_x + int(26 * math.cos(math.radians(angle)))
        end_y = burst_y + int(26 * math.sin(math.radians(angle)))
        draw.line([(burst_x, burst_y), (end_x, end_y)], fill=(240, 200, 90), width=3)
    draw.ellipse([burst_x - 8, burst_y - 8, burst_x + 8, burst_y + 8], fill=(240, 200, 90))
    draw.rectangle([left, top, left + width - 1, top + height - 1], outline=INK, width=2)


def draw_story(draw, x, y, width, headline, summary):
    head_font = load_font(SANS_BOLD, 21)
    body_font = load_font(SANS, 16)
    y = draw_wrapped(draw, x, y, headline, head_font, INK, width, 2)
    y = draw_wrapped(draw, x, y + 2, summary, body_font, (60, 60, 60), width, 1)
    return y


def build_page():
    page = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(page)
    content_left = MARGIN
    content_width = PAGE - 2 * MARGIN
    masthead_font = load_font(SERIF_BOLD, 62)
    date_font = load_font(SANS_BOLD, 25)
    kicker_font = load_font(SANS_BOLD, 19)
    lead_font = load_font(SERIF_BOLD, 52)
    standfirst_font = load_font(SERIF, 24)
    caption_font = load_font(SANS, 16)
    cursor = 30
    cursor = draw_centered(draw, cursor, "THE WORLD IN ONE DAY", masthead_font, INK, PAGE)
    draw.line([(MARGIN, cursor + 4), (PAGE - MARGIN, cursor + 4)], fill=RULE, width=2)
    cursor += 14
    cursor = draw_centered(draw, cursor, "WEDNESDAY 25 NOVEMBER 2026", date_font, ACCENT, PAGE)
    draw.line([(MARGIN, cursor + 4), (PAGE - MARGIN, cursor + 4)], fill=RULE, width=4)
    cursor += 16
    cursor = draw_centered(draw, cursor, "LEAD  •  WASHINGTON / TEHRAN", kicker_font, ACCENT, PAGE)
    cursor += 4
    cursor = draw_wrapped(
        draw,
        content_left,
        cursor,
        "TRUMP: WAR FUNDING SECURED THROUGH JANUARY",
        lead_font,
        INK,
        content_width,
        4,
    )
    cursor += 6
    cursor = draw_wrapped(
        draw,
        content_left,
        cursor,
        "Iran claims it downed US MQ-9 and Lucas drones over the Strait of Hormuz as tensions rise.",
        standfirst_font,
        (50, 50, 50),
        content_width,
        3,
    )
    cursor += 10
    scene_top = cursor
    scene_height = 250
    draw_strait_scene(draw, content_left, scene_top, content_width, scene_height)
    cursor = scene_top + scene_height + 8
    cursor = draw_wrapped(
        draw,
        content_left,
        cursor,
        "The Strait of Hormuz, where Iran says it brought down two US drones.",
        caption_font,
        (80, 80, 80),
        content_width,
        1,
    )
    cursor += 12
    draw.line([(MARGIN, cursor), (PAGE - MARGIN, cursor)], fill=RULE, width=2)
    cursor += 14
    stories = [
        (
            "HOUTHI STRIKE HITS RIYADH'S TALLEST TOWER",
            "11 injured in the second strike on the capital in under a week.",
        ),
        (
            "HUAWEI CONVICTED ON 10 OF 12 COUNTS",
            "US jury finds the Chinese tech giant guilty on most charges.",
        ),
        ("CIA SYSTEM BREACHED", "An unclassified agency system was hacked, officials confirm."),
        (
            "TRUMP PROPOSES TARIFFS ON 14 PARTNERS",
            "New duties floated for fourteen trading partners.",
        ),
        ("US ECONOMY GREW 4.3% IN Q3", "Third-quarter GDP revised sharply upward."),
        (
            "PAKISTAN'S FIRST ASTRONAUT REACHES TIANGONG",
            "Joins China's space station aboard Shenzhou-24.",
        ),
        (
            "ISRAELI STRIKE KILLS HAMAS SECURITY CHIEF",
            "Senior Hamas security figure killed in a Gaza strike.",
        ),
    ]
    column_width = int((content_width - 28) / 2)
    left_x = content_left
    right_x = content_left + column_width + 28
    left_y = cursor
    right_y = cursor
    for index, story in enumerate(stories):
        headline, summary = story
        if index % 2 == 0:
            left_y = draw_story(draw, left_x, left_y, column_width, headline, summary)
            left_y += 12
        else:
            right_y = draw_story(draw, right_x, right_y, column_width, headline, summary)
            right_y += 12
    bottom = max(left_y, right_y)
    draw.line([(MARGIN, bottom + 4), (PAGE - MARGIN, bottom + 4)], fill=RULE, width=2)
    footer_font = load_font(SANS, 15)
    footer = "THE WORLD IN ONE DAY — 25 NOVEMBER 2026"
    footer_width = draw.textlength(footer, font=footer_font)
    draw.text(((PAGE - footer_width) / 2, bottom + 12), footer, font=footer_font, fill=(90, 90, 90))
    return page


def main():
    front_page = build_page()
    front_page.save("entry.png", format="PNG")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
